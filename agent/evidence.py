"""Evidence store: every piece of tool output gets an ID (S1, S2, ...).

The LLM only ever *sees* a trimmed copy; the verifier checks claims against the
full original text kept here. This is what makes the final report auditable.
"""
from dataclasses import dataclass


@dataclass
class Evidence:
    id: str
    kind: str  # "result" (search hit) or "article" (full fetched page)
    tool: str
    title: str
    url: str | None
    published: str | None
    text: str


class EvidenceStore:
    def __init__(self):
        self._items = {}
        self._n = 0

    def __len__(self):
        return len(self._items)

    def add(self, kind, tool, title, url, published, text):
        if url:
            existing = self.find_by_url(url, kind)
            if existing:
                return existing
        self._n += 1
        ev = Evidence(f"S{self._n}", kind, tool, title or "(untitled)", url, published, text or "")
        self._items[ev.id] = ev
        return ev

    def get(self, sid):
        return self._items.get(str(sid).strip().upper())

    def find_by_url(self, url, kind=None):
        for ev in self._items.values():
            if ev.url == url and (kind is None or ev.kind == kind):
                return ev
        return None

    def all(self):
        return list(self._items.values())

    def digest(self, limit=40):
        lines = []
        for ev in self.all()[-limit:]:
            full = ", FULL TEXT" if ev.kind == "article" else ""
            if "news.google.com" in (ev.url or ""):
                full = ", headline-only, not fetchable"
            date = ev.published[:10] if ev.published else "no date"
            lines.append(f"{ev.id} [{ev.tool}{full}] {date} | {ev.title[:90]}")
        return "\n".join(lines) or "(nothing collected yet)"