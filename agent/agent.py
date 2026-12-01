"""The agent: PLAN -> (ACT -> OBSERVE)* -> WRITE -> VERIFY."""
import json
from datetime import datetime, timezone

from . import config, prompts
from .evidence import EvidenceStore
from .llm import LLMRateLimitError
from .tools import safe_call
from .verifier import verify_report


class ResearchAgent:
    def __init__(self, llm, tools, logger, max_steps=None, lookback_days=None):
        self.llm = llm
        self.tools = tools
        self.log = logger
        self.max_steps = max_steps or config.MAX_STEPS
        self.lookback_days = lookback_days or config.LOOKBACK_DAYS
        self.store = EvidenceStore()
        self.history = []   # one dict per step: step, tool, args, ok, summary, detail
        self.failures = []  # tool errors / empty results, for the report
        self.unfetchable = set()  # URLs whose fetch already failed

    # ------------------------------------------------------------ public
    def run(self, goal):
        self.log.event("goal", goal)
        plan = self._plan(goal)
        self._act_loop(goal, plan)
        draft = self._write(goal)
        report, audit = verify_report(draft, self.store, self.lookback_days)
        self.log.event(
            "verify",
            f"{audit['claims_verified']}/{audit['claims_total']} claims verified; "
            f"{len(report['developments'])} developments kept",
            rejected=audit["rejected"],
        )
        return self._assemble(goal, plan, report, audit)

    # ------------------------------------------------------------ 1. plan
    def _plan(self, goal):
        user = (
            f"GOAL: {goal}\nTODAY: {self._today()}\n"
            f"LOOKBACK: last {self.lookback_days} days\nTOOL-CALL BUDGET: {self.max_steps}\n\n"
            f"TOOLS:\n{self._tool_desc()}"
        )
        try:
            plan = self.llm.chat_json(prompts.PLAN_SYSTEM, user, max_tokens=1200)
        except LLMRateLimitError as e:
            self.log.event("rate_limit", "NVIDIA API rate limit (40 RPM) exceeded during planning.", error=str(e))
            return {"interpretation": goal, "subtopics": [], "steps": [],
                    "success_criteria": "", "fallback_strategy": ""}
        except (ValueError, RuntimeError) as e:
            self.log.event("plan_failed", f"planner failed: {e}")
            return {"interpretation": goal, "subtopics": [], "steps": [],
                    "success_criteria": "", "fallback_strategy": ""}
        self.log.event("plan", self._format_plan(plan), plan=plan)
        return plan

    # ------------------------------------------------------------ 2-3. act / observe
    def _act_loop(self, goal, plan):
        seen = set()
        for step in range(1, self.max_steps + 1):
            try:
                d = self.llm.chat_json(
                    prompts.ACT_SYSTEM, self._decide_prompt(goal, plan, step),
                    max_tokens=700, temperature=0.2,
                )
            except ValueError as e:
                self._note(step, None, {}, False, "model returned invalid JSON; step skipped", str(e))
                continue
            except LLMRateLimitError as e:
                self.log.event(
                    "rate_limit",
                    f"NVIDIA API rate limit (40 RPM) exceeded at step {step}; moving to report",
                    error=str(e),
                )
                return
            except RuntimeError as e:
                self.log.event("llm_error", f"LLM call failed at step {step}; moving to report", error=str(e))
                return

            action = str(d.get("action", "")).strip()
            args = d.get("args") if isinstance(d.get("args"), dict) else {}
            self.log.event("thought", f"step {step}: {d.get('thought', '')}")

            if action == "finish":
                if len(self.store) == 0 and step < self.max_steps:
                    self._note(step, None, {}, False,
                               "finish rejected: no evidence collected yet",
                               "You must gather evidence before finishing.")
                    continue
                self.log.event("finish", f"agent finished after {step} step(s)")
                return
            if action not in self.tools:
                self._note(step, action, args, False, f"unknown tool '{action}'",
                           f"Valid tools: {', '.join(self.tools)}")
                continue

            shown = dict(args)  # what the model asked for (e.g. source_id), used in messages
            args = self._resolve_args(action, args)
            if action == "fetch_article" and args.get("url") in self.unfetchable:
                self._note(step, action, args, False,
                           f"{action}({self._short_args(shown)}) already failed earlier; skipped",
                           "That page cannot be fetched. Pick a different source_id or finish.")
                continue
            key = (action, json.dumps(args, sort_keys=True))
            if key in seen:
                self._note(step, action, args, False,
                           f"{action}({self._short_args(shown)}) duplicate call skipped",
                           "You already made this exact call. Change tool or query.")
                continue
            seen.add(key)
            self._execute(step, action, args, shown)

        self.log.event("step_limit", f"step budget ({self.max_steps}) exhausted; moving to report")

    def _execute(self, step, action, args, shown=None):
        self.log.event("tool_call", f"step {step}: {action}({json.dumps(args)})", tool=action, args=args)
        res = safe_call(self.tools, action, args)
        label = f"{action}({self._short_args(shown if shown is not None else args)})"

        if not res.ok:
            if action == "fetch_article":
                self.unfetchable.add(args.get("url"))
            msg = f"{label} FAILED: {res.error}"
            self.failures.append({"step": step, "tool": action, "args": args,
                                  "kind": "error", "problem": res.error})
            self.log.event("failure", f"step {step}: {msg}", tool=action, error=res.error)
            self._note(step, action, args, False, msg,
                       "Tool failed. Choose a different tool or rephrase the query.")
            return
        if not res.items:
            msg = f"{label} returned 0 results"
            self.failures.append({"step": step, "tool": action, "args": args,
                                  "kind": "empty", "problem": "0 results"})
            self.log.event("failure", f"step {step}: {msg}", tool=action)
            self._note(step, action, args, False, msg,
                       "Empty result. Rephrase the query or use another source.")
            return

        ids, lines = [], []
        for it in res.items:
            published = it.get("published")
            if action == "fetch_article":
                parent = self.store.find_by_url(it["url"], "result")
                if parent:
                    published = parent.published
                    it = {**it, "title": parent.title}
            ev = self.store.add(
                "article" if action == "fetch_article" else "result",
                action, it.get("title"), it.get("url"), published, it.get("text"),
            )
            ids.append(ev.id)
            date = (published or "no date")[:10]
            preview = it.get("text", "")[: 800 if action == "fetch_article" else 200].replace("\n", " ")
            lines.append(f"[{ev.id}] {date} | {ev.title[:100]}\n     {preview}")

        summary = f"{action}({self._short_args(args)}) -> {len(ids)} item(s): {', '.join(ids)}"
        self.log.event("observation", f"step {step}: {summary}", ids=ids)
        self._note(step, action, args, True, summary, "\n".join(lines))

    # ------------------------------------------------------------ 4. write
    def _write(self, goal):
        if len(self.store) == 0:
            return {"summary": "No evidence could be collected, so no report was produced.",
                    "developments": [], "conflicts": [],
                    "limitations": ["All tool calls failed or returned nothing."]}
        user = (
            f"GOAL: {goal}\nTODAY: {self._today()}\n\n"
            f"TOOL FAILURES DURING RESEARCH: {json.dumps(self.failures) if self.failures else 'none'}\n\n"
            f"EVIDENCE:\n{self._evidence_for_writer()}"
        )
        try:
            draft = self.llm.chat_json(prompts.WRITE_SYSTEM, user, max_tokens=3000)
        except LLMRateLimitError as e:
            self.log.event("rate_limit", "NVIDIA API rate limit (40 RPM) exceeded during report writing.", error=str(e))
            return {"summary": "NVIDIA API rate limit (40 RPM) exceeded while generating the report. Please wait a minute and retry.",
                    "developments": [], "conflicts": [],
                    "limitations": ["NVIDIA API rate limit (40 RPM) exceeded during report generation."]}
        except (ValueError, RuntimeError) as e:
            self.log.event("write_failed", f"writer failed: {e}")
            return {"summary": "The writer module failed to produce valid output.",
                    "developments": [], "conflicts": [],
                    "limitations": ["Report generation failed (invalid JSON)."]}
        self.log.event("write", f"draft contains {len(draft.get('developments') or [])} development(s)")
        return draft

    # ------------------------------------------------------------ helpers
    def _note(self, step, tool, args, ok, summary, detail):
        self.history.append({"step": step, "tool": tool, "args": args, "ok": ok,
                             "summary": summary, "detail": detail})
        if tool is None or tool not in self.tools or summary.endswith("duplicate call skipped"):
            self.log.event("note", f"step {step}: {summary}")

    def _resolve_args(self, action, args):
        if action == "fetch_article" and "url" not in args:
            ev = self.store.get(args.get("source_id", ""))
            return {"url": ev.url if ev and ev.url else ""}
        return args

    def _decide_prompt(self, goal, plan, step):
        hist = "\n".join(f"{h['step']}. {h['summary']}" for h in self.history) or "(none yet)"
        latest = self.history[-1]["detail"] if self.history else "(nothing yet)"
        return (
            f"GOAL: {goal}\nTODAY: {self._today()}\n\n"
            f"PLAN: {json.dumps(plan)[:2000]}\n\nTOOLS:\n{self._tool_desc()}\n\n"
            f"STEP {step} of {self.max_steps}\n\nHISTORY:\n{hist}\n\n"
            f"LATEST OBSERVATION:\n{latest}\n\nEVIDENCE SO FAR:\n{self.store.digest()}\n\n"
            f"CANNOT BE FETCHED (do not retry): {self._dead_ids() or 'none'}\n\n"
            "Decide the next action."
        )

    def _dead_ids(self):
        return ", ".join(e.id for e in self.store.all() if e.url in self.unfetchable)

    def _evidence_for_writer(self):
        items = sorted(self.store.all(), key=lambda e: e.kind != "article")  # full text first
        blocks, used = [], 0
        for ev in items[: config.WRITER_MAX_ITEMS]:
            text = ev.text[: 2500 if ev.kind == "article" else 600]
            block = (f"[{ev.id}] ({ev.tool}) {ev.title}\nURL: {ev.url}\n"
                     f"Published: {ev.published or 'unknown'}\nTEXT: {text}")
            if used + len(block) > config.WRITER_CHAR_BUDGET:
                break
            blocks.append(block)
            used += len(block)
        return "\n\n".join(blocks)

    def _assemble(self, goal, plan, report, audit):
        failures = []
        for f in self.failures:
            rec = next((h for h in self.history
                        if h["step"] > f["step"] and h["ok"]
                        and (h["tool"], json.dumps(h["args"], sort_keys=True))
                        != (f["tool"], json.dumps(f["args"], sort_keys=True))), None)
            failures.append({**f, "recovered_by": f"step {rec['step']}: {rec['tool']}" if rec else None})
        cited = {c.get("source_id", "").strip().upper()
                 for d in report["developments"] for c in d["claims"]}
        sources = {}
        for sid in sorted(cited):
            ev = self.store.get(sid)
            if ev:
                sources[sid] = {"title": ev.title, "url": ev.url,
                                "published": ev.published, "tool": ev.tool}
        return {
            "goal": goal,
            "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "model": self.llm.model,
            "lookback_days": self.lookback_days,
            "plan": plan,
            "steps": [{"step": h["step"], "ok": h["ok"], "summary": h["summary"]} for h in self.history],
            "failures": failures,
            "report": report,
            "verification": audit,
            "sources": sources,
        }

    def _tool_desc(self):
        return "\n".join(f"- {t.name}: {t.description}" for t in self.tools.values())

    @staticmethod
    def _short_args(args):
        return ", ".join(f"{k}={str(v)[:60]!r}" for k, v in args.items())

    @staticmethod
    def _today():
        return datetime.now(timezone.utc).strftime("%Y-%m-%d")

    @staticmethod
    def _format_plan(plan):
        lines = [f"Interpretation: {plan.get('interpretation', '?')}"]
        lines.append("Subtopics: " + "; ".join(map(str, plan.get("subtopics", []))))
        for i, s in enumerate(plan.get("steps", []), 1):
            if isinstance(s, dict):
                lines.append(f"  {i}. [{s.get('tool', '?')}] {s.get('purpose', '')}")
        lines.append(f"Success: {plan.get('success_criteria', '?')}")
        lines.append(f"Fallback: {plan.get('fallback_strategy', '?')}")
        return "\n" + "\n".join(lines)