"""Task registration and lookup."""
from __future__ import annotations
from threading import RLock
from typing import Iterable
from .models import Task


class TaskRegistry:
    def __init__(self) -> None:
        self._tasks: dict[str, Task] = {}
        self._lock = RLock()

    def register(self, task: Task, *, replace: bool = False) -> None:
        with self._lock:
            if task.name in self._tasks and not replace:
                raise ValueError(f"task already registered: {task.name}")
            self._tasks[task.name] = task

    def register_many(self, tasks: Iterable[Task], *, replace: bool = False) -> None:
        # Validate first so registration is atomic from the caller's perspective.
        items = list(tasks)
        names = [item.name for item in items]
        if len(names) != len(set(names)):
            raise ValueError("duplicate task names in batch")
        with self._lock:
            if not replace:
                conflicts = set(names).intersection(self._tasks)
                if conflicts:
                    raise ValueError(f"tasks already registered: {sorted(conflicts)}")
            self._tasks.update({item.name: item for item in items})

    def get(self, name: str) -> Task:
        with self._lock:
            try:
                return self._tasks[name]
            except KeyError:
                raise KeyError(f"unknown task: {name}") from None

    def remove(self, name: str) -> Task:
        with self._lock:
            return self._tasks.pop(name)

    def clear(self) -> None:
        with self._lock:
            self._tasks.clear()

    def names(self) -> list[str]:
        with self._lock:
            return sorted(self._tasks)

    def snapshot(self) -> dict[str, Task]:
        with self._lock:
            return dict(self._tasks)

    def __len__(self) -> int:
        with self._lock:
            return len(self._tasks)
