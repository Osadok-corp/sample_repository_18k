"""Testing helpers for pipeline authors."""
from __future__ import annotations
from typing import Any, Callable
from .engine import Pipeline
from .models import Task


def run_task(function: Callable[..., Any], **kwargs: Any) -> Any:
    return function(**kwargs)


def run_pipeline(tasks: list[Task]) -> dict[str, Any]:
    pipeline = Pipeline()
    for task in tasks:
        pipeline.add(task)
    result = pipeline.run()
    return {"success": result.succeeded, "values": result.values(),
            "failures": result.failed_tasks}


def flaky_function(failures: int, value: Any = "ok") -> Callable[[], Any]:
    calls = {"count": 0}
    def execute() -> Any:
        calls["count"] += 1
        if calls["count"] <= failures:
            raise RuntimeError("planned transient failure")
        return value
    return execute
