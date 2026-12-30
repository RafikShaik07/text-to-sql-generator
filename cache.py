"""3.4 Redis caching: skip re-calling Gemini for a repeated (schema, question) pair.

Falls back to an in-memory dict and keeps working if no Redis server is
reachable, so the app still runs during local testing without one.
"""
import hashlib
import json
import os

_memory_cache = {}


def _key(schema: str, question: str) -> str:
    raw = f"{schema.strip()}||{question.strip().lower()}"
    return "text2sql:" + hashlib.sha256(raw.encode()).hexdigest()


def _get_client():
    try:
        import redis
        url = os.getenv("REDIS_URL", "redis://localhost:6379/0")
        client = redis.from_url(url, socket_connect_timeout=1)
        client.ping()
        return client
    except Exception:
        return None  # no server reachable -> caller falls back to memory


def cached_run(schema: str, question: str, compute_fn, ttl_seconds: int = 3600) -> tuple:
    """Returns (ticket_dict, was_cached: bool)."""
    key = _key(schema, question)
    client = _get_client()

    if client is not None:
        hit = client.get(key)
        if hit is not None:
            return json.loads(hit), True
        result = compute_fn()
        client.setex(key, ttl_seconds, json.dumps(result))
        return result, False

    # Redis unreachable: fall back to an in-memory cache for this process only
    if key in _memory_cache:
        return _memory_cache[key], True
    result = compute_fn()
    _memory_cache[key] = result
    return result, False
