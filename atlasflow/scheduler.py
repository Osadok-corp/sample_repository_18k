"""Simple interval scheduler for recurring pipelines."""
from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from threading import Event, Thread, RLock
from typing import Callable
import time


@dataclass
class Schedule:
    name: str
    callback: Callable[[], object]
    interval: float
    next_run: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    enabled: bool = True
    runs: int = 0
    last_error: str | None = None

    def __post_init__(self) -> None:
        if self.interval <= 0:
            raise ValueError("interval must be positive")


class Scheduler:
    def __init__(self, poll_interval: float = 0.25) -> None:
        self.poll_interval = poll_interval
        self._schedules: dict[str, Schedule] = {}
        self._lock = RLock()
        self._stop = Event()
        self._thread: Thread | None = None

    def add(self, schedule: Schedule) -> None:
        with self._lock:
            if schedule.name in self._schedules:
                raise ValueError(f"duplicate schedule: {schedule.name}")
            self._schedules[schedule.name] = schedule

    def remove(self, name: str) -> None:
        with self._lock:
            del self._schedules[name]

    def start(self) -> None:
        if self._thread and self._thread.is_alive():
            return
        self._stop.clear()
        self._thread = Thread(target=self._loop, daemon=True)
        self._thread.start()

    def _loop(self) -> None:
        while not self._stop.is_set():
            now = datetime.now(timezone.utc)
            with self._lock:
                due = [s for s in self._schedules.values()
                       if s.enabled and s.next_run <= now]
            for schedule in due:
                try:
                    schedule.callback()
                    schedule.runs += 1
                    schedule.last_error = None
                except Exception as exc:
                    schedule.last_error = f"{type(exc).__name__}: {exc}"
                finally:
                    schedule.next_run = now + timedelta(seconds=schedule.interval)
            self._stop.wait(self.poll_interval)

    def stop(self, timeout: float | None = 2.0) -> None:
        self._stop.set()
        if self._thread:
            self._thread.join(timeout)

    def snapshot(self) -> list[dict[str, object]]:
        with self._lock:
            return [{"name": s.name, "enabled": s.enabled, "runs": s.runs,
                     "next_run": s.next_run.isoformat(), "last_error": s.last_error}
                    for s in self._schedules.values()]
