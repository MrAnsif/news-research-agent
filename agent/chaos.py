"""Failure-injection HARNESS (not agent logic).

Wraps one real tool so it misbehaves. The agent has no knowledge of this; it must
notice the failure from the tool result and recover on its own.

Usage:  python main.py --topic "..." --inject hn_search:timeout
Modes:  timeout (raises Timeout) | error (HTTP 503) | empty (ok but zero results)
"""
import functools

import requests

from .tools import ToolResult, ToolSpec

MODES = ("timeout", "error", "empty")


def apply_chaos(tools, spec, logger=None):
    name, _, mode = spec.partition(":")
    mode = mode or "timeout"
    if name not in tools:
        raise SystemExit(f"--inject: unknown tool '{name}'. Options: {', '.join(tools)}")
    if mode not in MODES:
        raise SystemExit(f"--inject: unknown mode '{mode}'. Options: {', '.join(MODES)}")
    original = tools[name]

    @functools.wraps(original.fn)  # keeps the real signature visible to safe_call
    def broken(*args, **kwargs):
        if mode == "timeout":
            raise requests.Timeout("injected failure: simulated read timeout")
        if mode == "error":
            raise requests.HTTPError("injected failure: simulated HTTP 503")
        return ToolResult(ok=True, items=[])

    patched = dict(tools)
    patched[name] = ToolSpec(name, broken, original.description)
    if logger:
        logger.event("chaos", f"Failure injected into '{name}' (mode={mode})")
    return patched
