"""Configuration loading and environment overrides."""
from __future__ import annotations
import json
import os
from pathlib import Path
from typing import Any


def parse_value(raw: str) -> Any:
    lowered = raw.lower()
    if lowered in ("true", "false"):
        return lowered == "true"
    if lowered in ("none", "null"):
        return None
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        return float(raw)
    except ValueError:
        pass
    try:
        return json.loads(raw)
    except (ValueError, TypeError):
        return raw


def load_config(path: str | Path | None = None, prefix: str = "ATLASFLOW_") -> dict[str, Any]:
    config: dict[str, Any] = {}
    if path is not None:
        with open(path, "r", encoding="utf-8") as stream:
            loaded = json.load(stream)
        if not isinstance(loaded, dict):
            raise ValueError("configuration root must be an object")
        config.update(loaded)
    for key, value in os.environ.items():
        if key.startswith(prefix):
            config[key[len(prefix):].lower()] = parse_value(value)
    return config


def merge_config(*parts: dict[str, Any]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for part in parts:
        for key, value in part.items():
            if isinstance(value, dict) and isinstance(result.get(key), dict):
                result[key] = merge_config(result[key], value)
            else:
                result[key] = value
    return result
