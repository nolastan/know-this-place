#!/usr/bin/env python3
"""One structured call to a local Ollama model. Stdlib only.

The news pipeline runs its judgement stages as short, separate requests to a
local model rather than one long agent session: each call gets one article and
one question, answers in JSON a schema constrains, and holds no memory between
calls. `extract_ollama.py` (stage 3) and `publish.py` (stage 5) both use it.
"""
from __future__ import annotations

import json
import os
import time
import urllib.error
import urllib.request

DEFAULT_MODEL = os.environ.get("NEWS_MODEL", "qwen3.8:27b")
DEFAULT_HOST = os.environ.get("OLLAMA_HOST_URL", "http://localhost:11434")


def reachable(host: str = DEFAULT_HOST, model: str = DEFAULT_MODEL) -> str | None:
    """None when the server answers and has the model; otherwise why not."""
    try:
        with urllib.request.urlopen(f"{host.rstrip('/')}/api/tags", timeout=10) as r:
            tags = json.loads(r.read().decode("utf-8"))
    except Exception as exc:  # noqa: BLE001
        return f"Ollama is not answering at {host}: {exc}"
    names = {m.get("name") for m in tags.get("models", [])}
    if model not in names:
        return f"Ollama has no model {model!r} (it has {', '.join(sorted(n for n in names if n))})"
    return None


PROBE_SCHEMA = {"type": "object", "properties": {"answer": {"type": "string"}},
                "required": ["answer"]}


def generates(host: str = DEFAULT_HOST, model: str = DEFAULT_MODEL,
              timeout: int = 90) -> str | None:
    """None when the model answers a one-line prompt; otherwise why not.
    `reachable` is not enough: on 18 Dec /api/tags answered all day while every
    /api/chat ran away to its timeout (a nine-day-old `ollama serve` that only a
    restart cured), and the runs ground through four minutes a story for hours.
    A healthy model answers this in seconds, a cold one in well under a minute."""
    try:
        chat_json("Answer in JSON.", "What is the capital of France?", PROBE_SCHEMA,
                  model=model, host=host, num_ctx=2048, timeout=timeout, think=False)
    except Exception as exc:  # noqa: BLE001 — any failure to answer is the answer
        return (f"Ollama at {host} is up but {model} does not finish a one-line answer "
                f"({exc}); restart the Ollama app")
    return None


def chat_json(system: str, user: str, schema: dict, *, model: str = DEFAULT_MODEL,
              host: str = DEFAULT_HOST, num_ctx: int = 8192, timeout: int = 300,
              think: bool | None = None) -> tuple[dict, dict]:
    """(parsed JSON object, timing stats). Raises RuntimeError on any failure."""
    payload: dict = {
        "model": model,
        "stream": False,
        "format": schema,
        "options": {"temperature": 0.0, "num_ctx": num_ctx},
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": user}],
    }
    if think is not None:
        payload["think"] = think
    req = urllib.request.Request(
        f"{host.rstrip('/')}/api/chat", data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    t0 = time.monotonic()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        raise RuntimeError(f"Ollama HTTP {exc.code}: "
                           f"{exc.read().decode('utf-8', 'replace')[:300]}") from exc
    except Exception as exc:  # noqa: BLE001
        raise RuntimeError(f"Ollama request failed: {exc}") from exc
    content = ((body.get("message") or {}).get("content") or "").strip()
    if not content:
        raise RuntimeError("Ollama returned empty message content")
    try:
        parsed = json.loads(content)
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Ollama output was not JSON: {content[:200]}") from exc
    if not isinstance(parsed, dict):
        raise RuntimeError("Ollama JSON output was not an object")
    return parsed, {"elapsed": time.monotonic() - t0,
                    "prompt_tokens": body.get("prompt_eval_count") or 0,
                    "eval_tokens": body.get("eval_count") or 0}
