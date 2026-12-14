"""Core domain models shared by AtlasFlow components."""
from __future__ import annotations
from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Callable, Mapping
from datetime import datetime, timezone
import uuid


class TaskStatus(str, Enum):
    PENDING = "pending"
    READY = "ready"
    RUNNING = "running"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    SKIPPED = "skipped"
    CANCELLED = "cancelled"


@dataclass
class TaskContext:
    """Mutable execution context passed to task functions."""
    run_id: str
    task_id: str
    attempt: int = 1
    metadata: dict[str, Any] = field(default_factory=dict)
    started_at: datetime | None = None

    def mark_started(self) -> None:
        self.started_at = datetime.now(timezone.utc)

    def child(self, task_id: str) -> "TaskContext":
        return TaskContext(self.run_id, task_id, self.attempt, dict(self.metadata))


@dataclass
class Task:
    """A unit of work in a pipeline."""
    name: str
    function: Callable[..., Any]
    dependencies: list[str] = field(default_factory=list)
    retries: int = 0
    timeout: float | None = None
    tags: set[str] = field(default_factory=set)
    task_id: str = field(default_factory=lambda: uuid.uuid4().hex[:12])
    enabled: bool = True

    def __post_init__(self) -> None:
        if not self.name:
            raise ValueError("task name cannot be empty")
        if self.retries < 0:
            raise ValueError("retries must be non-negative")
        if self.timeout is not None and self.timeout <= 0:
            raise ValueError("timeout must be positive")


@dataclass
class TaskRecord:
    task: Task
    status: TaskStatus = TaskStatus.PENDING
    result: Any = None
    error: str | None = None
    attempts: int = 0
    started_at: datetime | None = None
    finished_at: datetime | None = None

    @property
    def duration(self) -> float | None:
        if self.started_at is None or self.finished_at is None:
            return None
        return (self.finished_at - self.started_at).total_seconds()


@dataclass
class PipelineResult:
    run_id: str
    records: dict[str, TaskRecord]
    started_at: datetime
    finished_at: datetime

    @property
    def succeeded(self) -> bool:
        return all(r.status in (TaskStatus.SUCCEEDED, TaskStatus.SKIPPED)
                   for r in self.records.values())

    @property
    def failed_tasks(self) -> list[str]:
        return [name for name, rec in self.records.items()
                if rec.status == TaskStatus.FAILED]

    def values(self) -> dict[str, Any]:
        return {name: rec.result for name, rec in self.records.items()
                if rec.status == TaskStatus.SUCCEEDED}
