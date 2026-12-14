"""SQLite-backed run history."""
from __future__ import annotations
import sqlite3
from pathlib import Path
from threading import RLock
from typing import Any
from .serialization import dumps, loads


class RunStore:
    def __init__(self, path: str | Path = ":memory:") -> None:
        self.path = str(path)
        self._lock = RLock()
        self._connection = sqlite3.connect(self.path, check_same_thread=False)
        self._connection.execute("""
            CREATE TABLE IF NOT EXISTS runs (
                run_id TEXT PRIMARY KEY,
                created_at TEXT NOT NULL,
                status TEXT NOT NULL,
                payload TEXT NOT NULL
            )
        """)
        self._connection.commit()

    def save(self, run_id: str, created_at: str, status: str, payload: Any) -> None:
        encoded = dumps(payload)
        with self._lock, self._connection:
            self._connection.execute(
                "INSERT OR REPLACE INTO runs(run_id, created_at, status, payload) VALUES (?, ?, ?, ?)",
                (run_id, created_at, status, encoded))

    def get(self, run_id: str) -> dict[str, Any] | None:
        with self._lock:
            row = self._connection.execute(
                "SELECT run_id, created_at, status, payload FROM runs WHERE run_id = ?",
                (run_id,)).fetchone()
        if row is None:
            return None
        return {"run_id": row[0], "created_at": row[1], "status": row[2],
                "payload": loads(row[3])}

    def list_runs(self, *, status: str | None = None, limit: int = 100) -> list[dict[str, Any]]:
        query = "SELECT run_id, created_at, status FROM runs"
        args: tuple[Any, ...] = ()
        if status is not None:
            query += " WHERE status = ?"
            args = (status,)
        query += " ORDER BY created_at DESC LIMIT ?"
        args += (limit,)
        with self._lock:
            rows = self._connection.execute(query, args).fetchall()
        return [{"run_id": row[0], "created_at": row[1], "status": row[2]} for row in rows]

    def close(self) -> None:
        with self._lock:
            self._connection.close()
