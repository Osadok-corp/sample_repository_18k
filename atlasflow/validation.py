"""Input validation helpers."""
from __future__ import annotations
from typing import Any
from .models import Task


def validate_task_mapping(data: dict[str, Any]) -> list[str]:
    errors = []
    if not isinstance(data.get("name"), str) or not data["name"].strip():
        errors.append("name must be a non-empty string")
    if "dependencies" in data and not isinstance(data["dependencies"], list):
        errors.append("dependencies must be a list")
    if "retries" in data and (not isinstance(data["retries"], int) or data["retries"] < 0):
        errors.append("retries must be a non-negative integer")
    return errors


def validate_pipeline(tasks: list[Task]) -> list[str]:
    errors = []
    names = [task.name for task in tasks]
    if len(names) != len(set(names)):
        errors.append("task names must be unique")
    known = set(names)
    for task in tasks:
        for dep in task.dependencies:
            if dep not in known:
                errors.append(f"{task.name}: unknown dependency {dep}")
    return errors
