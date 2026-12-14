"""Dependency graph validation and traversal."""
from __future__ import annotations
from collections import defaultdict, deque
from typing import Iterable
from .models import Task


class GraphError(ValueError):
    pass


class DependencyGraph:
    def __init__(self, tasks: Iterable[Task]) -> None:
        self.tasks = {task.name: task for task in tasks}
        self.parents: dict[str, set[str]] = defaultdict(set)
        self.children: dict[str, set[str]] = defaultdict(set)
        self._build()

    def _build(self) -> None:
        for name, task in self.tasks.items():
            for dependency in task.dependencies:
                if dependency not in self.tasks:
                    raise GraphError(f"{name!r} depends on unknown task {dependency!r}")
                if dependency == name:
                    raise GraphError(f"task {name!r} cannot depend on itself")
                self.parents[name].add(dependency)
                self.children[dependency].add(name)

    def topological_order(self) -> list[str]:
        indegree = {name: len(self.parents[name]) for name in self.tasks}
        ready = deque(name for name, degree in indegree.items() if degree == 0)
        result: list[str] = []
        while ready:
            current = ready.popleft()
            result.append(current)
            for child in sorted(self.children[current]):
                indegree[child] -= 1
                if indegree[child] == 0:
                    ready.append(child)
        if len(result) != len(self.tasks):
            cyclic = sorted(set(self.tasks) - set(result))
            raise GraphError(f"dependency cycle detected involving: {cyclic}")
        return result

    def ancestors(self, name: str) -> set[str]:
        if name not in self.tasks:
            raise KeyError(name)
        found: set[str] = set()
        queue = list(self.parents[name])
        while queue:
            node = queue.pop()
            if node not in found:
                found.add(node)
                queue.extend(self.parents[node])
        return found

    def descendants(self, name: str) -> set[str]:
        if name not in self.tasks:
            raise KeyError(name)
        found: set[str] = set()
        queue = list(self.children[name])
        while queue:
            node = queue.pop()
            if node not in found:
                found.add(node)
                queue.extend(self.children[node])
        return found

    def ready_tasks(self, completed: set[str]) -> list[str]:
        return [name for name in self.tasks
                if name not in completed and self.parents[name].issubset(completed)]
