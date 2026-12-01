import re
from datetime import datetime, timezone


def parse_dt(value):
    """Parse an ISO-8601 string into an aware datetime, or None."""
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt


def normalize(text):
    """Lowercase, strip punctuation, collapse whitespace (for quote matching)."""
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]+", " ", str(text).lower())).strip()
