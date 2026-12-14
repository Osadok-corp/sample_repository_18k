"""Reusable task and run filters."""
from __future__ import annotations
from typing import Iterable
from .models import Task, TaskRecord, TaskStatus


def by_tag(tasks: Iterable[Task], tag: str) -> list[Task]:
    return [task for task in tasks if tag in task.tags]


def by_status(records: dict[str, TaskRecord], status: TaskStatus) -> list[str]:
    return [name for name, record in records.items() if record.status == status]


def match_name(names: Iterable[str], pattern: str, *, case_sensitive: bool = False) -> list[str]:
    if not case_sensitive:
        pattern = pattern.casefold()
        return [name for name in names if pattern in name.casefold()]
    return [name for name in names if pattern in name]


def select_enabled(tasks: Iterable[Task]) -> list[Task]:
    return [task for task in tasks if task.enabled]
