"""Execution metrics aggregation."""
from __future__ import annotations
from collections import defaultdict
from threading import RLock
from time import time
from typing import Any


class Metrics:
    def __init__(self) -> None:
        self._counters: dict[str, int] = defaultdict(int)
        self._gauges: dict[str, float] = {}
        self._samples: dict[str, list[float]] = defaultdict(list)
        self._lock = RLock()

    def increment(self, name: str, amount: int = 1) -> int:
        with self._lock:
            self._counters[name] += amount
            return self._counters[name]

    def gauge(self, name: str, value: float) -> None:
        with self._lock:
            self._gauges[name] = float(value)

    def observe(self, name: str, value: float) -> None:
        with self._lock:
            self._samples[name].append(float(value))

    def snapshot(self) -> dict[str, Any]:
        with self._lock:
            samples = {}
            for name, values in self._samples.items():
                ordered = sorted(values)
                samples[name] = {
                    "count": len(values),
                    "min": ordered[0] if ordered else None,
                    "max": ordered[-1] if ordered else None,
                    "mean": sum(values) / len(values) if values else None,
                    "p95": ordered[int(0.95 * (len(ordered) - 1))] if ordered else None,
                }
            return {"counters": dict(self._counters), "gauges": dict(self._gauges),
                    "samples": samples, "captured_at": time()}
