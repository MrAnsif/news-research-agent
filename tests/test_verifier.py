from datetime import datetime, timedelta, timezone

from agent.evidence import EvidenceStore
from agent.verifier import verify_report


def make_store():
    s = EvidenceStore()
    now = datetime.now(timezone.utc).isoformat()
    old = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
    s.add("article", "fetch_article", "T", "http://a", now,
          "Acme released Model-X today, a 70B parameter open-weights model under Apache 2.0.")
    s.add("result", "hn_search", "Old", "http://b", old, "An ancient story about something from long ago.")
    return s


def report(claims):
    return {"developments": [{"title": "D", "claims": claims}], "conflicts": []}


def test_valid_quote_kept_with_punctuation_and_case_differences():
    rep, audit = verify_report(
        report([{"text": "x", "source_id": "s1", "quote": "a 70B parameter open-weights model, under Apache 2.0"}]),
        make_store(), 7)
    assert audit["claims_verified"] == 1 and len(rep["developments"]) == 1


def test_fabricated_quote_rejected_and_development_dropped():
    rep, audit = verify_report(
        report([{"text": "x", "source_id": "S1", "quote": "Acme raised two billion dollars in funding"}]),
        make_store(), 7)
    assert rep["developments"] == []
    assert audit["rejected"][0]["reason"] == "quote not found in source text"


def test_unknown_source_rejected():
    _, audit = verify_report(
        report([{"text": "x", "source_id": "S99", "quote": "some made up quote here"}]), make_store(), 7)
    assert audit["rejected"][0]["reason"] == "unknown source id"


def test_stale_source_rejected():
    _, audit = verify_report(
        report([{"text": "x", "source_id": "S2", "quote": "ancient story about something from long ago"}]),
        make_store(), 7)
    assert "outside the date window" in audit["rejected"][0]["reason"]


def test_short_quote_rejected():
    _, audit = verify_report(
        report([{"text": "x", "source_id": "S1", "quote": "Acme released"}]), make_store(), 7)
    assert "shorter" in audit["rejected"][0]["reason"]


def test_conflict_with_unknown_source_dropped():
    r = {"developments": [], "conflicts": [{"issue": "i", "source_ids": ["S1", "S42"], "detail": "d"}]}
    rep, _ = verify_report(r, make_store(), 7)
    assert rep["conflicts"] == []
