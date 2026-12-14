"""In-memory cache with TTL and optional capacity bound."""
from __future__ import annotations
from dataclasses import dataclass
from threading import RLock
from time import monotonic
from typing import Any


@dataclass
class CacheEntry:
    value: Any
    expires_at: float | None
    created_at: float


class Cache:
    def __init__(self, max_size: int = 1024, default_ttl: float | None = None) -> None:
        if max_size < 1:
            raise ValueError("max_size must be positive")
        self.max_size = max_size
        self.default_ttl = default_ttl
        self._data: dict[str, CacheEntry] = {}
        self._lock = RLock()
        self.hits = 0
        self.misses = 0

    def set(self, key: str, value: Any, ttl: float | None = None) -> None:
        lifetime = self.default_ttl if ttl is None else ttl
        now = monotonic()
        expires = None if lifetime is None else now + lifetime
        with self._lock:
            self._purge_expired(now)
            if key not in self._data and len(self._data) >= self.max_size:
                oldest = min(self._data, key=lambda k: self._data[k].created_at)
                del self._data[oldest]
            self._data[key] = CacheEntry(value, expires, now)

    def get(self, key: str, default: Any = None) -> Any:
        now = monotonic()
        with self._lock:
            entry = self._data.get(key)
            if entry is None:
                self.misses += 1
                return default
            if entry.expires_at is not None and entry.expires_at <= now:
                del self._data[key]
                self.misses += 1
                return default
            self.hits += 1
            return entry.value

    def _purge_expired(self, now: float) -> None:
        expired = [key for key, entry in self._data.items()
                   if entry.expires_at is not None and entry.expires_at <= now]
        for key in expired:
            del self._data[key]

    def delete(self, key: str) -> bool:
        with self._lock:
            return self._data.pop(key, None) is not None

    def clear(self) -> None:
        with self._lock:
            self._data.clear()
            self.hits = self.misses = 0

    def stats(self) -> dict[str, int | float]:
        with self._lock:
            total = self.hits + self.misses
            return {"size": len(self._data), "hits": self.hits, "misses": self.misses,
                    "hit_rate": self.hits / total if total else 0.0}
