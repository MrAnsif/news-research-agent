"""Machine-check the writer's report against the stored evidence.

A claim survives only if (1) its source ID exists, (2) its quote actually appears in
that source's text (after normalisation), and (3) the source is inside the date window.
Anything else is dropped and listed in the audit. The LLM cannot talk its way past this.
"""
from datetime import datetime, timedelta, timezone

from .utils import normalize, parse_dt

MIN_QUOTE_WORDS = 4


def check_claim(claim, store, cutoff):
    ev = store.get(claim.get("source_id", ""))
    if ev is None:
        return False, "unknown source id"
    nq = normalize(claim.get("quote", ""))
    if len(nq.split()) < MIN_QUOTE_WORDS:
        return False, f"quote shorter than {MIN_QUOTE_WORDS} words"
    if nq not in normalize(ev.text):
        return False, "quote not found in source text"
    dt = parse_dt(ev.published)
    if dt and dt < cutoff:
        return False, f"source is outside the date window ({ev.published[:10]})"
    return True, ""


def verify_report(report, store, lookback_days):
    cutoff = datetime.now(timezone.utc) - timedelta(days=lookback_days + 1)
    audit = {"claims_total": 0, "claims_verified": 0, "rejected": []}
    kept = []
    for dev in report.get("developments") or []:
        good = []
        for claim in dev.get("claims") or []:
            audit["claims_total"] += 1
            ok, reason = check_claim(claim, store, cutoff)
            if ok:
                audit["claims_verified"] += 1
                good.append(claim)
            else:
                audit["rejected"].append(
                    {"development": dev.get("title"), "claim": claim.get("text"),
                     "source_id": claim.get("source_id"), "reason": reason}
                )
        if good:
            kept.append({**dev, "claims": good})
        else:
            audit["rejected"].append(
                {"development": dev.get("title"), "claim": None, "source_id": None,
                 "reason": "development dropped: no verifiable claims"}
            )
    conflicts = [
        c for c in (report.get("conflicts") or [])
        if c.get("source_ids") and all(store.get(s) for s in c["source_ids"])
    ]
    return {**report, "developments": kept, "conflicts": conflicts}, audit
