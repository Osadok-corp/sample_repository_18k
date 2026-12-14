"""Human-readable rendering of pipeline results."""
from __future__ import annotations
from .models import PipelineResult


def render_summary(result: PipelineResult) -> str:
    rows = []
    for name, record in result.records.items():
        duration = "-" if record.duration is None else f"{record.duration:.3f}s"
        rows.append(f"{name:24} {record.status.value:10} attempts={record.attempts:<3} {duration}")
    header = f"Run {result.run_id} | {'SUCCESS' if result.succeeded else 'FAILURE'}"
    return "\n".join([header, "-" * len(header), *rows])


def render_dict(result: PipelineResult) -> dict[str, object]:
    return {
        "run_id": result.run_id,
        "succeeded": result.succeeded,
        "failed_tasks": result.failed_tasks,
        "tasks": {
            name: {"status": record.status.value, "attempts": record.attempts,
                   "duration": record.duration, "error": record.error}
            for name, record in result.records.items()
        },
    }
