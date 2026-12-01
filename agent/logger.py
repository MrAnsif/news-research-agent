"""Structured run log: every event goes to trace.jsonl and (optionally) the console."""
import json
from datetime import datetime, timezone
from pathlib import Path


class RunLogger:
    def __init__(self, path=None, quiet=False):
        self.path = Path(path) if path else None
        self.quiet = quiet
        if self.path:
            self.path.parent.mkdir(parents=True, exist_ok=True)

    def event(self, kind, message="", **data):
        record = {
            "ts": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "kind": kind,
            "message": message,
            **data,
        }
        if self.path:
            with open(self.path, "a", encoding="utf-8") as f:
                f.write(json.dumps(record, ensure_ascii=False, default=str) + "\n")
        if not self.quiet:
            print(f"[{kind.upper()}] {message}", flush=True)
