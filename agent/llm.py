"""Thin wrapper over NVIDIA's OpenAI-compatible endpoint with retries + JSON parsing."""
import json
import re
import time

from openai import OpenAI, OpenAIError, RateLimitError

from . import config


class LLMRateLimitError(RuntimeError):
    """Raised when the LLM provider rejects requests due to rate limits (HTTP 429)."""


def _is_rate_limit(err):
    return isinstance(err, RateLimitError) or getattr(err, "status_code", None) == 429 or "429" in str(err)


def extract_json(text):
    """Pull the first JSON object out of a model reply (tolerates ``` fences / chatter)."""
    text = (text or "").strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", text, re.S)
    if fence:
        text = fence.group(1).strip()
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        raise ValueError("no JSON object found in model reply")
    return json.loads(text[start : end + 1])  # JSONDecodeError is a ValueError


class LLM:
    def __init__(self, logger, client=None, model=None):
        self.log = logger
        self.model = model or config.NVIDIA_MODEL
        self.client = client or OpenAI(
            base_url=config.NVIDIA_BASE_URL, api_key=config.NVIDIA_API_KEY, timeout=60
        )

    def chat(self, system, user, temperature=0.2, max_tokens=2048):
        last = None
        for attempt in range(1, config.LLM_RETRIES + 1):
            try:
                resp = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {"role": "system", "content": system},
                        {"role": "user", "content": user},
                    ],
                    temperature=temperature,
                    max_tokens=max_tokens,
                    extra_body={"reasoning_effort": "none"},
                )
                message = resp.choices[0].message
                content = message.content

                if not content or not content.strip():
                    raise RuntimeError(
                        f"Model returned empty content. "
                        f"finish_reason={resp.choices[0].finish_reason}"
                    )
                return content
            except OpenAIError as e:  # rate limit, timeout, 5xx, connection...
                last = e
                if attempt < config.LLM_RETRIES:
                    wait = 2**attempt
                    self.log.event(
                        "llm_retry",
                        f"LLM call failed (attempt {attempt}); retrying in {wait}s",
                        error=str(e)[:200],
                    )
                    time.sleep(wait)
        if last is not None and _is_rate_limit(last):
            raise LLMRateLimitError(f"NVIDIA API rate limit (40 RPM) exceeded after {config.LLM_RETRIES} attempts: {last}")
        raise RuntimeError(f"LLM failed after {config.LLM_RETRIES} attempts: {last}")

    def chat_json(self, system, user, **kw):
        raw = self.chat(system, user, **kw)
        try:
            return extract_json(raw)
        except ValueError as e:
            self.log.event("llm_json_repair", f"Reply was not valid JSON ({e}); asking again",
                           raw_reply=raw[:400])
            raw = self.chat(
                system,
                user + "\n\nYour previous reply was not valid JSON. "
                "Reply with ONLY one valid JSON object and nothing else.",
                **kw,
            )
            return extract_json(raw)