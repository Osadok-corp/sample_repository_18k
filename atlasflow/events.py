"""Lightweight event dispatcher."""
from __future__ import annotations
from collections import defaultdict
from threading import RLock
from typing import Callable, Any


class EventBus:
    def __init__(self) -> None:
        self._listeners: dict[str, list[Callable[..., Any]]] = defaultdict(list)
        self._lock = RLock()

    def subscribe(self, event: str, callback: Callable[..., Any]) -> Callable[[], None]:
        with self._lock:
            self._listeners[event].append(callback)
        def unsubscribe() -> None:
            with self._lock:
                if callback in self._listeners[event]:
                    self._listeners[event].remove(callback)
        return unsubscribe

    def publish(self, event: str, **payload: Any) -> list[Any]:
        with self._lock:
            listeners = list(self._listeners.get(event, ()))
        results = []
        for callback in listeners:
            results.append(callback(**payload))
        return results

    def listener_count(self, event: str | None = None) -> int:
        with self._lock:
            if event is not None:
                return len(self._listeners.get(event, ()))
            return sum(map(len, self._listeners.values()))
