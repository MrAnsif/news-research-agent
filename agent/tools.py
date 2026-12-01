"""Tool layer: plain Python functions that hit free, keyless public APIs.

The LLM never calls these directly. It names a tool + args; the agent executes it
via safe_call(), which turns every failure into a ToolResult(ok=False, ...).
"""
import html
import inspect
import re
import time
import xml.etree.ElementTree as ET
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import parse_qs, urlparse

import requests
import trafilatura

from . import config
from .utils import parse_dt

UA = {"User-Agent": "news-research-agent/1.0 (take-home assessment)"}


@dataclass
class ToolResult:
    ok: bool
    items: list = field(default_factory=list)  # dicts: title, url, published, text
    error: str | None = None


@dataclass
class ToolSpec:
    name: str
    fn: callable
    description: str  # shown to the LLM


# ---------- helpers ----------
def _get(url, params=None, retries=2):
    """GET with retry + backoff on timeouts, connection errors, 429 and 5xx."""
    for attempt in range(max(0, retries) + 1):
        try:
            r = requests.get(url, params=params, headers=UA, timeout=config.HTTP_TIMEOUT)
            if r.status_code >= 500 or r.status_code == 429:
                raise requests.HTTPError(f"HTTP {r.status_code}", response=r)
            r.raise_for_status()  # other 4xx -> raised immediately (not retryable)
            return r
        except (requests.Timeout, requests.ConnectionError, requests.HTTPError) as e:
            resp = getattr(e, "response", None)
            retryable = resp is None or resp.status_code >= 500 or resp.status_code == 429
            if not retryable or attempt >= retries:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError("unreachable")


def _days(days):
    return max(1, min(int(days), 30))


def _cutoff(days):
    return datetime.now(timezone.utc) - timedelta(days=days)


def _strip_html(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()


# ---------- tools ----------
def hn_search(query: str, days: int = 7) -> ToolResult:
    """Hacker News stories matching `query` created in the last `days` days."""
    days = _days(days)
    cutoff = int(_cutoff(days).timestamp())
    r = _get(
        "https://hn.algolia.com/api/v1/search",
        params={
            "query": query,
            "tags": "story",
            "numericFilters": f"created_at_i>{cutoff}",
            "hitsPerPage": 10,
        },
    )
    items = []
    for h in r.json().get("hits", []):
        title = h.get("title") or ""
        if not title:
            continue
        hn_link = f"https://news.ycombinator.com/item?id={h.get('objectID')}"
        text = f"{title}. Hacker News: {h.get('points', 0)} points, {h.get('num_comments', 0)} comments."
        if h.get("story_text"):
            text += " " + _strip_html(h["story_text"])[:800]
        items.append(
            {"title": title, "url": h.get("url") or hn_link, "published": h.get("created_at"), "text": text}
        )
    return ToolResult(ok=True, items=items)


def google_news(query: str, days: int = 7) -> ToolResult:
    """Google News RSS search restricted to the last `days` days (headlines + outlet)."""
    days = _days(days)
    r = _get(
        "https://news.google.com/rss/search",
        params={"q": f"{query} when:{days}d", "hl": "en-IN", "gl": "IN", "ceid": "IN:en"},
    )
    root = ET.fromstring(r.content)
    cutoff = _cutoff(days)
    items = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        source = (it.findtext("source") or "").strip()
        published = None
        try:
            dt = parsedate_to_datetime(it.findtext("pubDate"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            if dt < cutoff:
                continue
            published = dt.isoformat()
        except (TypeError, ValueError):
            pass
        if title:
            items.append(
                {"title": title, "url": link, "published": published,
                 "text": f"{title} (source: {source or 'unknown'})"}
            )
        if len(items) >= 10:
            break
    return ToolResult(ok=True, items=items)


def arxiv_search(query: str, days: int = 7) -> ToolResult:
    """arXiv papers matching `query` submitted in the last `days` days (title + abstract)."""
    days = _days(days)
    r = _get(
        "https://export.arxiv.org/api/query",
        params={
            "search_query": f"all:{query}",
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": 15,
        },
    )
    ns = {"a": "http://www.w3.org/2005/Atom"}
    root = ET.fromstring(r.content)
    cutoff = _cutoff(days)
    items = []
    for e in root.findall("a:entry", ns):
        published = e.findtext("a:published", default="", namespaces=ns)
        dt = parse_dt(published)
        if dt and dt < cutoff:
            continue
        title = " ".join((e.findtext("a:title", default="", namespaces=ns)).split())
        summary = " ".join((e.findtext("a:summary", default="", namespaces=ns)).split())
        items.append(
            {"title": title, "url": e.findtext("a:id", default="", namespaces=ns),
             "published": published or None, "text": f"{title}. {summary}"}
        )
    return ToolResult(ok=True, items=items[:8])


def fetch_article(url: str) -> ToolResult:
    """Download a web page and extract its main readable text."""
    if not str(url).startswith(("http://", "https://")):
        return ToolResult(ok=False, error="invalid or missing URL")
    if "news.google.com" in str(url):
        return ToolResult(
            ok=False,
            error="Google News links are JS redirects and cannot be fetched; "
                  "use the headline as evidence or fetch a link from hn_search/bing_news instead",
        )
    r = _get(url, retries=1)
    ctype = r.headers.get("content-type", "")
    if "html" not in ctype and "text" not in ctype:
        return ToolResult(ok=False, error=f"unsupported content type: {ctype or 'unknown'}")
    text = trafilatura.extract(r.text, include_comments=False, include_tables=False)
    if not text or len(text) < 200:
        return ToolResult(
            ok=False,
            error="could not extract article text (paywall, JS-rendered page or redirect)",
        )
    return ToolResult(
        ok=True,
        items=[{"title": url, "url": url, "published": None, "text": text[: config.ARTICLE_STORE_CHARS]}],
    )


def bing_news(query: str, days: int = 7) -> ToolResult:
    """Bing News RSS. Links are decoded to the real article URL, so fetch_article works on them."""
    days = _days(days)
    params = {"q": query, "format": "rss", "setlang": "en-US",
              "qft": 'interval="8"' if days <= 7 else 'sortbydate="1"'}
    r = _get("https://www.bing.com/news/search", params=params)
    root = ET.fromstring(r.content)
    cutoff = _cutoff(days)
    items = []
    for it in root.iter("item"):
        title = (it.findtext("title") or "").strip()
        link = (it.findtext("link") or "").strip()
        real = parse_qs(urlparse(link).query).get("url", [link])[0]  # unwrap bing click-tracker
        desc = _strip_html(it.findtext("description"))
        published = None
        try:
            dt = parsedate_to_datetime(it.findtext("pubDate"))
            if dt.tzinfo is None:
                dt = dt.replace(tzinfo=timezone.utc)
            if dt < cutoff:
                continue
            published = dt.isoformat()
        except (TypeError, ValueError):
            pass
        if title:
            items.append({"title": title, "url": real, "published": published,
                          "text": f"{title}. {desc}".strip()})
        if len(items) >= 10:
            break
    return ToolResult(ok=True, items=items)


def hf_models(query: str = "", days: int = 7) -> ToolResult:
    """Newly created text-generation models on Hugging Face, ranked by likes (primary source for model releases)."""
    days = _days(days)
    params = {"filter": "text-generation", "sort": "createdAt", "direction": "-1", "limit": 100}
    if query:
        params["search"] = query
    r = _get("https://huggingface.co/api/models", params=params)
    cutoff = _cutoff(days)
    rows = []
    for m in r.json():
        dt = parse_dt(m.get("createdAt"))
        if dt and dt >= cutoff:
            rows.append(m)
    rows.sort(key=lambda m: (m.get("likes", 0), m.get("downloads", 0)), reverse=True)
    items = []
    for m in rows[:8]:
        mid = m.get("id") or m.get("modelId")
        tags = ", ".join(m.get("tags", [])[:12])
        text = (f"{mid}: new text-generation model on Hugging Face, created {(m.get('createdAt') or '')[:10]}, "
                f"{m.get('likes', 0)} likes, {m.get('downloads', 0)} downloads. Tags: {tags}.")
        items.append({"title": mid, "url": f"https://huggingface.co/{mid}",
                      "published": m.get("createdAt"), "text": text})
    return ToolResult(ok=True, items=items)


def build_tools():
    return {
        "hn_search": ToolSpec(
            "hn_search", hn_search,
            "Search Hacker News stories from the last N days. args: query (str), days (int, default 7). "
            "Best for tech, software, AI, startups.",
        ),
        "google_news": ToolSpec(
            "google_news", google_news,
            "Search Google News headlines from the last N days. args: query (str), days (int, default 7). "
            "Broad coverage of any topic; returns headlines + outlet ONLY. Its links CANNOT be fetched.",
        ),
        "bing_news": ToolSpec(
            "bing_news", bing_news,
            "Search Bing News from the last N days. args: query (str), days (int, default 7). "
            "Returns headline + snippet with REAL article URLs, so fetch_article works on these.",
        ),
        "hf_models": ToolSpec(
            "hf_models", hf_models,
            "Newly created text-generation models on Hugging Face (last N days), ranked by likes; "
            "includes license tags. args: query (optional str), days (int, default 7). "
            "Use only for AI/ML model topics.",
        ),
        "arxiv_search": ToolSpec(
            "arxiv_search", arxiv_search,
            "Search arXiv preprints submitted in the last N days. args: query (str), days (int, default 7). "
            "Only useful for science / ML / CS research topics; returns abstracts.",
        ),
        "fetch_article": ToolSpec(
            "fetch_article", fetch_article,
            "Fetch full text of a page found earlier. args: source_id (e.g. 'S3'). Works for hn_search and "
            "bing_news items; NEVER for google_news items. May fail on paywalled or JS-heavy sites.",
        ),
    }


def safe_call(tools, name, args):
    """Validate args, run the tool, and convert any exception into ToolResult(ok=False)."""
    spec = tools.get(name)
    if spec is None:
        return ToolResult(ok=False, error=f"unknown tool '{name}'")
    sig = inspect.signature(spec.fn)
    clean = {k: v for k, v in (args or {}).items() if k in sig.parameters}
    try:
        sig.bind(**clean)
    except TypeError as e:
        return ToolResult(ok=False, error=f"bad arguments: {e}")
    try:
        res = spec.fn(**clean)
    except Exception as e:  # noqa: BLE001 - tools must never crash the agent
        return ToolResult(ok=False, error=f"{type(e).__name__}: {e}")
    if not isinstance(res, ToolResult):
        return ToolResult(ok=False, error="tool returned an unexpected type")
    return res