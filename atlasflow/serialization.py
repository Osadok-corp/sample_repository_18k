"""Stable JSON serialization helpers."""
from __future__ import annotations
import json
from datetime import date, datetime
from enum import Enum
from typing import Any


def _default(value: Any) -> Any:
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, Enum):
        return value.value
    if hasattr(value, "__dict__"):
        return value.__dict__
    raise TypeError(f"cannot serialize {type(value).__name__}")


def dumps(value: Any, *, pretty: bool = False) -> str:
    return json.dumps(value, default=_default, sort_keys=True,
                      indent=2 if pretty else None, separators=None if pretty else (",", ":"))


def loads(value: str) -> Any:
    return json.loads(value)


def clone(value: Any) -> Any:
    return loads(dumps(value))


def canonical_hash(value: Any) -> str:
    import hashlib
    return hashlib.sha256(dumps(value).encode("utf-8")).hexdigest()
