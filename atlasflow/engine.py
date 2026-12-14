"""Synchronous pipeline execution engine."""
from __future__ import annotations
from datetime import datetime, timezone
import inspect
import time
import uuid
from typing import Any, Callable
from .models import Task, TaskStatus, TaskContext, TaskRecord, PipelineResult
from .registry import TaskRegistry
from .graph import DependencyGraph
from .retry import RetryPolicy
from .events import EventBus
from .metrics import Metrics


class Pipeline:
    def __init__(self, *, registry: TaskRegistry | None = None,
                 events: EventBus | None = None, metrics: Metrics | None = None) -> None:
        self.registry = registry or TaskRegistry()
        self.events = events or EventBus()
        self.metrics = metrics or Metrics()

    def add(self, task: Task) -> "Pipeline":
        self.registry.register(task)
        return self

    def add_function(self, name: str, function: Callable[..., Any],
                     dependencies: list[str] | None = None, retries: int = 0) -> "Pipeline":
        return self.add(Task(name, function, dependencies or [], retries=retries))

    def validate(self) -> list[str]:
        return DependencyGraph(self.registry.snapshot().values()).topological_order()

    def run(self, *, initial: dict[str, Any] | None = None) -> PipelineResult:
        started = datetime.now(timezone.utc)
        run_id = uuid.uuid4().hex
        tasks = self.registry.snapshot()
        graph = DependencyGraph(tasks.values())
        order = graph.topological_order()
        records = {name: TaskRecord(task) for name, task in tasks.items()}
        outputs = dict(initial or {})
        for name in order:
            task = tasks[name]
            record = records[name]
            if not task.enabled:
                record.status = TaskStatus.SKIPPED
                continue
            failed_dependencies = [dep for dep in task.dependencies
                                   if records[dep].status != TaskStatus.SUCCEEDED]
            if failed_dependencies:
                record.status = TaskStatus.SKIPPED
                record.error = f"dependencies did not succeed: {failed_dependencies}"
                continue
            record.status = TaskStatus.RUNNING
            record.started_at = datetime.now(timezone.utc)
            self.events.publish("task_started", run_id=run_id, task_name=name)
            policy = RetryPolicy(attempts=task.retries + 1)
            for attempt in range(1, policy.attempts + 1):
                record.attempts = attempt
                context = TaskContext(run_id, name, attempt)
                context.mark_started()
                try:
                    kwargs = {dep: outputs.get(dep) for dep in task.dependencies}
                    signature = inspect.signature(task.function)
                    if "context" in signature.parameters:
                        kwargs["context"] = context
                    result = task.function(**kwargs)
                    record.result = result
                    outputs[name] = result
                    record.status = TaskStatus.SUCCEEDED
                    break
                except Exception as exc:
                    record.error = f"{type(exc).__name__}: {exc}"
                    if attempt < policy.attempts:
                        time.sleep(policy.delay(attempt))
                    else:
                        record.status = TaskStatus.FAILED
            record.finished_at = datetime.now(timezone.utc)
            self.metrics.increment(f"task.{record.status.value}")
            if record.duration is not None:
                self.metrics.observe("task.duration_seconds", record.duration)
            self.events.publish("task_finished", run_id=run_id, task_name=name,
                                status=record.status.value, error=record.error)
        finished = datetime.now(timezone.utc)
        result = PipelineResult(run_id, records, started, finished)
        self.events.publish("pipeline_finished", run_id=run_id, succeeded=result.succeeded)
        return result
