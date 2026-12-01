# Verified News Research Agent

An autonomous agent that takes a goal such as *"Research and summarize the top 3 developments in
open-source LLMs from the last week"*, plans, gathers live data from free public sources, recovers from
failing tools, and writes a report in which **every claim is machine-verified against the source text**.

## How it works

1. **Plan** - the LLM prints a plan (interpretation, subtopics, intended tool calls, fallback) before acting.
2. **Act / Observe loop** - the LLM chooses one action at a time (JSON). The code executes it; the LLM never touches the internet. Results and failures are fed back so it can adapt. Capped at `MAX_STEPS`.
3. **Evidence store** - every result gets an ID (`S1`, `S2`...) and its full text is kept in code.
4. **Write** - the LLM drafts the report. Each claim needs a `source_id` and a verbatim quote.
5. **Verify** - plain Python checks that each quote really appears in the cited source, the ID exists, and the source is inside the date window. Failing claims are dropped and listed in an audit. The LLM cannot bypass this step.

## Tools (all free, no keys except the LLM)

| Tool | Source | Use |
|---|---|---|
| `hn_search` | Hacker News Algolia API | tech/AI/startup stories with a date filter |
| `bing_news` | Bing News RSS | headlines + snippets with real, fetchable article URLs |
| `google_news` | Google News RSS (`when:7d`) | broad headlines, any topic |
| `hf_models` | Hugging Face Hub API | newly created text-generation models ranked by likes (with license tags) |
| `arxiv_search` | arXiv API | recent research abstracts |
| `fetch_article` | `requests` + `trafilatura` | full text of a found page (`hn_search` / `bing_news`) |

## Setup

Requires Python 3.10+.

```bash
git clone https://github.com/MrAnsif/news-research-agent.git && cd news-research-agent
python -m venv .venv
# Windows: .venv\Scripts\activate      macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env          # Windows: copy .env.example .env
# edit .env and set NVIDIA_API_KEY=nvapi-...   (key from https://build.nvidia.com)
```

## Run

```bash
python main.py --topic "open-source LLMs"
python main.py "Research and summarize the top 3 developments in Indian EV startups from the last week"
```

Outputs go to `runs/<timestamp>/`: `report.md`, `report.json`, `trace.jsonl` (full event log).

### Demonstrate failure recovery (required deliverable)

The harness wraps one real tool so it misbehaves; the agent does not know and must recover:

```bash
python main.py --topic "open-source LLMs" --inject hn_search:timeout   # raises a timeout
python main.py --topic "open-source LLMs" --inject hn_search:error     # HTTP 503
python main.py --topic "open-source LLMs" --inject google_news:empty   # silently empty results
```

Look for `[FAILURE]` then a changed `thought`/tool in the console, and the "Failures and recovery" section in `report.md`.

## Tests (no network or API key needed)

```bash
python -m pytest -q
```

Covers the verifier (fabricated / stale / unknown-source claims), retry logic, error-to-result conversion,
JSON extraction, failure injection, and a full agent loop with a scripted LLM.

## Configuration (`.env`)

`NVIDIA_MODEL` (default `minimaxai/minimax-m3.1-flash`; check the exact ID on build.nvidia.com),
`MAX_STEPS` (`10`), `LOOKBACK_DAYS` (`7`).

## Assumptions and limitations

- Google News links are redirect URLs, so `fetch_article` often fails on them; the agent then relies on `bing_news`, `hn_search`, or headline evidence and the report says so.
- Quote verification is strict (normalised exact substring). It can reject a correct claim if the LLM lightly rewords a quote; it never accepts an invented one.
- A source's date is only as good as the API's metadata; articles without dates are accepted but flagged as "no date".
- NVIDIA's free API tier enforces a 40 RPM rate limit; if retries are exhausted, the agent logs `[RATE_LIMIT]` and exits gracefully with a report rather than crashing.
- No hardcoded answers: all planning, tool choice and writing are LLM-driven. The failure injector lives in `agent/chaos.py`, outside agent logic.
