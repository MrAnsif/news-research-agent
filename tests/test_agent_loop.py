"""End-to-end agent loop with a scripted fake LLM and fake tools (no network)."""
import requests

from agent import prompts
from agent.agent import ResearchAgent
from agent.llm import LLMRateLimitError
from agent.logger import RunLogger
from agent.tools import ToolResult, ToolSpec
from datetime import datetime, timezone

NOW = datetime.now(timezone.utc).isoformat()


class FakeLLM:
    model = "fake-model"

    def __init__(self, act_replies, write_reply):
        self.act = list(act_replies)
        self.write = write_reply

    def chat_json(self, system, user, **kw):
        if system is prompts.PLAN_SYSTEM:
            return {"interpretation": "i", "subtopics": ["a"], "steps": [{"tool": "hn_search", "purpose": "p"}],
                    "success_criteria": "s", "fallback_strategy": "f"}
        if system is prompts.ACT_SYSTEM:
            return self.act.pop(0)
        return self.write


def hn_timeout(query: str, days: int = 7):
    raise requests.Timeout("simulated")


def news_ok(query: str, days: int = 7):
    return ToolResult(True, [{"title": "Acme ships Model-X open weights", "url": "http://n/1", "published": NOW,
                              "text": "Acme ships Model-X open weights under Apache 2.0 license (source: Wire)"}])


def make_agent(llm):
    tools = {"hn_search": ToolSpec("hn_search", hn_timeout, "d"), "google_news": ToolSpec("google_news", news_ok, "d")}
    return ResearchAgent(llm, tools, RunLogger(None, quiet=True), max_steps=6, lookback_days=7)


def test_agent_recovers_from_failure_and_drops_fabricated_claim():
    llm = FakeLLM(
        act_replies=[
            {"thought": "try HN", "action": "hn_search", "args": {"query": "llm"}},
            {"thought": "HN failed, switch", "action": "google_news", "args": {"query": "llm"}},
            {"thought": "enough", "action": "finish", "args": {}},
        ],
        write_reply={"summary": "s", "limitations": [], "conflicts": [], "developments": [
            {"title": "Model-X", "why_it_matters": "w", "claims": [
                {"text": "Acme shipped it", "source_id": "S1", "quote": "Acme ships Model-X open weights under Apache 2.0"},
                {"text": "It cost $5B", "source_id": "S1", "quote": "the training run cost five billion dollars"}]}]},
    )
    result = make_agent(llm).run("goal")
    assert result["failures"][0]["tool"] == "hn_search"
    assert result["failures"][0]["recovered_by"] == "step 2: google_news"
    assert result["verification"]["claims_total"] == 2 and result["verification"]["claims_verified"] == 1
    assert len(result["report"]["developments"][0]["claims"]) == 1


def test_duplicate_call_and_early_finish_are_rejected():
    llm = FakeLLM(
        act_replies=[
            {"thought": "t", "action": "finish", "args": {}},                       # rejected: no evidence
            {"thought": "t", "action": "google_news", "args": {"query": "x"}},
            {"thought": "t", "action": "google_news", "args": {"query": "x"}},      # duplicate
            {"thought": "t", "action": "finish", "args": {}},
        ],
        write_reply={"summary": "s", "limitations": [], "conflicts": [], "developments": []},
    )
    agent = make_agent(llm)
    agent.run("goal")
    summaries = [h["summary"] for h in agent.history]
    assert any("finish rejected" in s for s in summaries)
    assert any("duplicate" in s for s in summaries)


def test_all_tools_failing_yields_honest_empty_report():
    llm = FakeLLM([{"thought": "t", "action": "hn_search", "args": {"query": "q"}}] * 6, {})
    result = make_agent(llm).run("goal")
    assert result["report"]["developments"] == []
    assert "No evidence" in result["report"]["summary"]


def test_rate_limit_does_not_crash_and_reports_40_rpm():
    class RateLimitedLLM:
        model = "fake-model"

        def chat_json(self, system, user, **kw):
            if system is prompts.PLAN_SYSTEM:
                return {"interpretation": "i", "subtopics": ["a"], "steps": [],
                        "success_criteria": "s", "fallback_strategy": "f"}
            if system is prompts.ACT_SYSTEM:
                if not getattr(self, "did_search", False):
                    self.did_search = True
                    return {"thought": "search", "action": "google_news", "args": {"query": "llm"}}
                raise LLMRateLimitError("NVIDIA API rate limit (40 RPM) exceeded")
            raise LLMRateLimitError("NVIDIA API rate limit (40 RPM) exceeded")

    result = make_agent(RateLimitedLLM()).run("goal")
    assert "NVIDIA API rate limit (40 RPM)" in result["report"]["summary"]
    assert any("40 RPM" in lim for lim in result["report"]["limitations"])
