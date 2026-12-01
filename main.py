"""CLI entry point.

  python main.py --topic "open-source LLMs"
  python main.py "Research the top 3 developments in Indian EV startups from the last week"
  python main.py --topic "open-source LLMs" --inject hn_search:timeout
"""
import argparse
import sys
from datetime import datetime
from pathlib import Path

from agent import config
from agent.agent import ResearchAgent
from agent.chaos import MODES, apply_chaos
from agent.llm import LLM
from agent.logger import RunLogger
from agent.reporter import save_outputs
from agent.tools import build_tools


def main():
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:  # noqa: BLE001
        pass

    p = argparse.ArgumentParser(description="Verified last-week news research agent")
    p.add_argument("goal", nargs="?", help="full natural-language goal")
    p.add_argument("--topic", help="shortcut: builds the 'top 3 developments' goal for this topic")
    p.add_argument("--inject", metavar="TOOL:MODE",
                   help=f"inject a failure into a tool (modes: {', '.join(MODES)})")
    p.add_argument("--max-steps", type=int, help="override tool-call budget")
    args = p.parse_args()

    goal = args.goal or (
        f"Research and summarize the top 3 developments in {args.topic} from the last week."
        if args.topic else None
    )
    if not goal:
        p.error("give a goal or --topic")
    if not config.NVIDIA_API_KEY:
        sys.exit("NVIDIA_API_KEY missing. Copy .env.example to .env and add your key.")

    run_dir = Path("runs") / datetime.now().strftime("%Y%m%d-%H%M%S")
    logger = RunLogger(run_dir / "trace.jsonl")
    tools = build_tools()
    if args.inject:
        tools = apply_chaos(tools, args.inject, logger)

    agent = ResearchAgent(LLM(logger), tools, logger, max_steps=args.max_steps)
    result = agent.run(goal)
    save_outputs(result, run_dir)
    print(f"\nDone. Report: {run_dir / 'report.md'}\n      Trace:  {run_dir / 'trace.jsonl'}")


if __name__ == "__main__":
    main()
