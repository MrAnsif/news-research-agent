"""Render the final result dict as Markdown + JSON files."""
import json
from pathlib import Path


def render_markdown(r):
    rep = r["report"]
    out = [f"# Research report", f"**Goal:** {r['goal']}", "",
           f"_Generated {r['generated_at']} by `{r['model']}` | window: last {r['lookback_days']} days_", "",
           "## Summary", rep.get("summary", ""), "", "## Top developments"]
    if not rep["developments"]:
        out.append("_No developments survived verification._")
    for i, d in enumerate(rep["developments"], 1):
        out += [f"### {i}. {d.get('title', '(untitled)')}", d.get("why_it_matters", ""), ""]
        for c in d["claims"]:
            sid = c["source_id"].strip().upper()
            src = r["sources"].get(sid, {})
            date = (src.get("published") or "no date")[:10]
            out.append(f"- {c['text']} **[{sid}]**({src.get('url')}) ({date})")
            out.append(f"  > \"{c['quote']}\"")
        out.append("")
    if rep["conflicts"]:
        out.append("## Conflicting information")
        for c in rep["conflicts"]:
            out.append(f"- **{c.get('issue')}** ({', '.join(c['source_ids'])}): {c.get('detail')}")
        out.append("")
    v = r["verification"]
    out += ["## Verification audit",
            f"{v['claims_verified']} of {v['claims_total']} claims passed automatic quote verification."]
    for rej in v["rejected"]:
        out.append(f"- rejected [{rej.get('source_id')}] \"{rej.get('claim')}\" - {rej['reason']}")
    out += ["", "## Agent trace", "**Plan**"]
    plan = r["plan"]
    out.append(f"- Interpretation: {plan.get('interpretation')}")
    for s in plan.get("steps", []):
        if isinstance(s, dict):
            out.append(f"- planned `{s.get('tool')}`: {s.get('purpose')}")
    out.append("")
    out.append("**Steps executed**")
    for s in r["steps"]:
        out.append(f"{s['step']}. {'OK' if s['ok'] else 'FAIL'} - {s['summary']}")
    if r["failures"]:
        out += ["", "**Failures and recovery**"]
        for f in r["failures"]:
            out.append(f"- step {f['step']} `{f['tool']}` {f['kind']}: {f['problem']} "
                       f"-> recovered by {f['recovered_by'] or 'nothing (unrecovered)'}")
    if rep.get("limitations"):
        out += ["", "## Limitations"] + [f"- {x}" for x in rep["limitations"]]
    return "\n".join(out) + "\n"


def save_outputs(result, run_dir):
    run_dir = Path(run_dir)
    run_dir.mkdir(parents=True, exist_ok=True)
    (run_dir / "report.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    (run_dir / "report.md").write_text(render_markdown(result), encoding="utf-8")
