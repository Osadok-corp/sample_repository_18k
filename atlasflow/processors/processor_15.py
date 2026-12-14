"""Composable row processors, module 15."""
from __future__ import annotations
from typing import Any, Callable, Iterable

PROCESSOR_VERSION = 15

def keep_non_empty(rows: Iterable[dict[str, Any]], field: str) -> list[dict[str, Any]]:
    return [row for row in rows if row.get(field) not in (None, '', [], {})]

def project(rows: Iterable[dict[str, Any]], fields: list[str]) -> list[dict[str, Any]]:
    return [{field: row.get(field) for field in fields} for row in rows]

def rename(rows: Iterable[dict[str, Any]], mapping: dict[str, str]) -> list[dict[str, Any]]:
    result = []
    for row in rows:
        result.append({mapping.get(key, key): value for key, value in row.items()})
    return result

def apply(rows: Iterable[dict[str, Any]], function: Callable[[dict[str, Any]], dict[str, Any]]) -> list[dict[str, Any]]:
    return [function(dict(row)) for row in rows]

def normalize_column_00(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_00 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_00")
        if isinstance(value, str):
            item["column_00"] = value.strip()
        result.append(item)
    return result

def fill_column_00(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_00 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_00") is None:
            item["column_00"] = default
        result.append(item)
    return result

def normalize_column_01(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_01 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_01")
        if isinstance(value, str):
            item["column_01"] = value.strip()
        result.append(item)
    return result

def fill_column_01(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_01 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_01") is None:
            item["column_01"] = default
        result.append(item)
    return result

def normalize_column_02(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_02 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_02")
        if isinstance(value, str):
            item["column_02"] = value.strip()
        result.append(item)
    return result

def fill_column_02(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_02 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_02") is None:
            item["column_02"] = default
        result.append(item)
    return result

def normalize_column_03(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_03 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_03")
        if isinstance(value, str):
            item["column_03"] = value.strip()
        result.append(item)
    return result

def fill_column_03(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_03 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_03") is None:
            item["column_03"] = default
        result.append(item)
    return result

def normalize_column_04(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_04 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_04")
        if isinstance(value, str):
            item["column_04"] = value.strip()
        result.append(item)
    return result

def fill_column_04(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_04 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_04") is None:
            item["column_04"] = default
        result.append(item)
    return result

def normalize_column_05(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_05 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_05")
        if isinstance(value, str):
            item["column_05"] = value.strip()
        result.append(item)
    return result

def fill_column_05(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_05 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_05") is None:
            item["column_05"] = default
        result.append(item)
    return result

def normalize_column_06(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_06 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_06")
        if isinstance(value, str):
            item["column_06"] = value.strip()
        result.append(item)
    return result

def fill_column_06(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_06 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_06") is None:
            item["column_06"] = default
        result.append(item)
    return result

def normalize_column_07(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_07 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_07")
        if isinstance(value, str):
            item["column_07"] = value.strip()
        result.append(item)
    return result

def fill_column_07(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_07 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_07") is None:
            item["column_07"] = default
        result.append(item)
    return result

def normalize_column_08(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_08 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_08")
        if isinstance(value, str):
            item["column_08"] = value.strip()
        result.append(item)
    return result

def fill_column_08(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_08 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_08") is None:
            item["column_08"] = default
        result.append(item)
    return result

def normalize_column_09(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_09 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_09")
        if isinstance(value, str):
            item["column_09"] = value.strip()
        result.append(item)
    return result

def fill_column_09(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_09 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_09") is None:
            item["column_09"] = default
        result.append(item)
    return result

def normalize_column_10(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_10 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_10")
        if isinstance(value, str):
            item["column_10"] = value.strip()
        result.append(item)
    return result

def fill_column_10(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_10 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_10") is None:
            item["column_10"] = default
        result.append(item)
    return result

def normalize_column_11(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_11 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_11")
        if isinstance(value, str):
            item["column_11"] = value.strip()
        result.append(item)
    return result

def fill_column_11(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_11 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_11") is None:
            item["column_11"] = default
        result.append(item)
    return result

def normalize_column_12(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_12 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_12")
        if isinstance(value, str):
            item["column_12"] = value.strip()
        result.append(item)
    return result

def fill_column_12(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_12 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_12") is None:
            item["column_12"] = default
        result.append(item)
    return result

def normalize_column_13(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_13 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_13")
        if isinstance(value, str):
            item["column_13"] = value.strip()
        result.append(item)
    return result

def fill_column_13(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_13 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_13") is None:
            item["column_13"] = default
        result.append(item)
    return result

def normalize_column_14(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_14 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_14")
        if isinstance(value, str):
            item["column_14"] = value.strip()
        result.append(item)
    return result

def fill_column_14(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_14 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_14") is None:
            item["column_14"] = default
        result.append(item)
    return result

def normalize_column_15(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_15 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_15")
        if isinstance(value, str):
            item["column_15"] = value.strip()
        result.append(item)
    return result

def fill_column_15(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_15 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_15") is None:
            item["column_15"] = default
        result.append(item)
    return result

def normalize_column_16(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_16 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_16")
        if isinstance(value, str):
            item["column_16"] = value.strip()
        result.append(item)
    return result

def fill_column_16(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_16 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_16") is None:
            item["column_16"] = default
        result.append(item)
    return result

def normalize_column_17(rows: Iterable[dict[str, Any]]) -> list[dict[str, Any]]:
    """Normalize whitespace in column_17 when the value is text."""
    result = []
    for row in rows:
        item = dict(row)
        value = item.get("column_17")
        if isinstance(value, str):
            item["column_17"] = value.strip()
        result.append(item)
    return result

def fill_column_17(rows: Iterable[dict[str, Any]], default: Any = None) -> list[dict[str, Any]]:
    """Fill missing column_17 values with a caller-provided default."""
    result = []
    for row in rows:
        item = dict(row)
        if item.get("column_17") is None:
            item["column_17"] = default
        result.append(item)
    return result
