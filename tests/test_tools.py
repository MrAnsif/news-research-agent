import pytest
import requests

from agent import tools as T
from agent.chaos import apply_chaos
from agent.llm import extract_json


class FakeResp:
    def __init__(self, payload=None, status=200, content=b"", text="", headers=None):
        self._payload, self.status_code, self.content = payload, status, content
        self.text, self.headers = text, headers or {"content-type": "text/html"}

    def json(self):
        return self._payload

    def raise_for_status(self):
        if self.status_code >= 400:
            raise requests.HTTPError(f"HTTP {self.status_code}", response=self)


def test_hn_search_parses_hits(monkeypatch):
    payload = {"hits": [{"title": "Cool LLM", "url": "http://x.com", "created_at": "2026-11-30T10:00:00Z",
                         "points": 120, "num_comments": 30, "objectID": "1"}]}
    monkeypatch.setattr(T.requests, "get", lambda *a, **k: FakeResp(payload))
    res = T.hn_search("llm", 7)
    assert res.ok and res.items[0]["title"] == "Cool LLM" and "120 points" in res.items[0]["text"]


def test_get_retries_on_503_then_gives_up(monkeypatch):
    calls = {"n": 0}

    def fake_get(*a, **k):
        calls["n"] += 1
        return FakeResp(status=503)

    monkeypatch.setattr(T.requests, "get", fake_get)
    monkeypatch.setattr(T.time, "sleep", lambda s: None)
    with pytest.raises(requests.HTTPError):
        T._get("http://x", retries=2)
    assert calls["n"] == 3


def test_get_does_not_retry_404(monkeypatch):
    calls = {"n": 0}

    def fake_get(*a, **k):
        calls["n"] += 1
        return FakeResp(status=404)

    monkeypatch.setattr(T.requests, "get", fake_get)
    with pytest.raises(requests.HTTPError):
        T._get("http://x", retries=2)
    assert calls["n"] == 1


def test_safe_call_converts_exceptions_unknown_tools_and_bad_args():
    def boom(query: str):
        raise requests.Timeout("slow")

    tools = {"boom": T.ToolSpec("boom", boom, "d")}
    assert "Timeout" in T.safe_call(tools, "boom", {"query": "q"}).error
    assert "unknown tool" in T.safe_call(tools, "nope", {}).error
    assert "bad arguments" in T.safe_call(tools, "boom", {}).error


def test_chaos_modes():
    base = {"hn_search": T.ToolSpec("hn_search", lambda query: T.ToolResult(True, [{"title": "x"}]), "d")}
    assert T.safe_call(apply_chaos(base, "hn_search:timeout"), "hn_search", {"query": "q"}).ok is False
    assert "503" in T.safe_call(apply_chaos(base, "hn_search:error"), "hn_search", {"query": "q"}).error
    empty = T.safe_call(apply_chaos(base, "hn_search:empty"), "hn_search", {"query": "q"})
    assert empty.ok and empty.items == []


def test_fetch_article_rejects_bad_url():
    assert T.fetch_article("not a url").ok is False


def test_extract_json_handles_fences_and_chatter():
    assert extract_json('Sure!\n```json\n{"a": 1}\n```') == {"a": 1}
    assert extract_json('here: {"a": {"b": 2}} done') == {"a": {"b": 2}}
    with pytest.raises(ValueError):
        extract_json("no json here")
