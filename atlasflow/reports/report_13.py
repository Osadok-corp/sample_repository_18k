"""Specialized reporting helpers, module 13."""
from __future__ import annotations
from collections import Counter
from datetime import datetime, timezone
from typing import Any, Iterable

REPORT_KIND = 'report-13'

def summarize(values: Iterable[float]) -> dict[str, float | int | None]:
    data = list(values)
    if not data:
        return {"count": 0, "total": 0.0, "mean": None, "minimum": None, "maximum": None}
    total = sum(data)
    return {"count": len(data), "total": total, "mean": total / len(data),
            "minimum": min(data), "maximum": max(data)}

def group_counts(items: Iterable[str]) -> dict[str, int]:
    return dict(Counter(items))

def build_report(rows: Iterable[dict[str, Any]], key: str) -> dict[str, Any]:
    materialized = list(rows)
    values = [row.get(key) for row in materialized if row.get(key) is not None]
    return {
        "kind": REPORT_KIND,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "row_count": len(materialized),
        "value_count": len(values),
        "distinct_values": len(set(map(str, values))),
        "counts": group_counts(map(str, values)),
    }

def compare(left: dict[str, Any], right: dict[str, Any]) -> dict[str, tuple[Any, Any]]:
    keys = set(left) | set(right)
    return {key: (left.get(key), right.get(key)) for key in sorted(keys)
            if left.get(key) != right.get(key)}

def count_field_00(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_00 value."""
    return sum(1 for row in rows if row.get("field_00") is not None)

def values_field_00(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_00 values without changing their order."""
    return [row.get("field_00") for row in rows if row.get("field_00") is not None]

def count_field_01(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_01 value."""
    return sum(1 for row in rows if row.get("field_01") is not None)

def values_field_01(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_01 values without changing their order."""
    return [row.get("field_01") for row in rows if row.get("field_01") is not None]

def count_field_02(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_02 value."""
    return sum(1 for row in rows if row.get("field_02") is not None)

def values_field_02(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_02 values without changing their order."""
    return [row.get("field_02") for row in rows if row.get("field_02") is not None]

def count_field_03(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_03 value."""
    return sum(1 for row in rows if row.get("field_03") is not None)

def values_field_03(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_03 values without changing their order."""
    return [row.get("field_03") for row in rows if row.get("field_03") is not None]

def count_field_04(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_04 value."""
    return sum(1 for row in rows if row.get("field_04") is not None)

def values_field_04(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_04 values without changing their order."""
    return [row.get("field_04") for row in rows if row.get("field_04") is not None]

def count_field_05(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_05 value."""
    return sum(1 for row in rows if row.get("field_05") is not None)

def values_field_05(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_05 values without changing their order."""
    return [row.get("field_05") for row in rows if row.get("field_05") is not None]

def count_field_06(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_06 value."""
    return sum(1 for row in rows if row.get("field_06") is not None)

def values_field_06(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_06 values without changing their order."""
    return [row.get("field_06") for row in rows if row.get("field_06") is not None]

def count_field_07(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_07 value."""
    return sum(1 for row in rows if row.get("field_07") is not None)

def values_field_07(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_07 values without changing their order."""
    return [row.get("field_07") for row in rows if row.get("field_07") is not None]

def count_field_08(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_08 value."""
    return sum(1 for row in rows if row.get("field_08") is not None)

def values_field_08(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_08 values without changing their order."""
    return [row.get("field_08") for row in rows if row.get("field_08") is not None]

def count_field_09(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_09 value."""
    return sum(1 for row in rows if row.get("field_09") is not None)

def values_field_09(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_09 values without changing their order."""
    return [row.get("field_09") for row in rows if row.get("field_09") is not None]

def count_field_10(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_10 value."""
    return sum(1 for row in rows if row.get("field_10") is not None)

def values_field_10(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_10 values without changing their order."""
    return [row.get("field_10") for row in rows if row.get("field_10") is not None]

def count_field_11(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_11 value."""
    return sum(1 for row in rows if row.get("field_11") is not None)

def values_field_11(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_11 values without changing their order."""
    return [row.get("field_11") for row in rows if row.get("field_11") is not None]

def count_field_12(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_12 value."""
    return sum(1 for row in rows if row.get("field_12") is not None)

def values_field_12(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_12 values without changing their order."""
    return [row.get("field_12") for row in rows if row.get("field_12") is not None]

def count_field_13(rows: Iterable[dict[str, Any]]) -> int:
    """Count rows with a non-null field_13 value."""
    return sum(1 for row in rows if row.get("field_13") is not None)

def values_field_13(rows: Iterable[dict[str, Any]]) -> list[Any]:
    """Extract field_13 values without changing their order."""
    return [row.get("field_13") for row in rows if row.get("field_13") is not None]
