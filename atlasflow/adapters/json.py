"""Configuration and validation helpers for the JSON adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class JSONOptions:
    indent: Any = None
    sort_keys: Any = None
    ensure_ascii: Any = None
    allow_nan: Any = None
    default: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "indent": self.indent,
            "sort_keys": self.sort_keys,
            "ensure_ascii": self.ensure_ascii,
            "allow_nan": self.allow_nan,
            "default": self.default,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.indent is not None and isinstance(self.indent, str) and not self.indent.strip():
            errors.append("indent cannot be blank")
        if self.sort_keys is not None and isinstance(self.sort_keys, str) and not self.sort_keys.strip():
            errors.append("sort_keys cannot be blank")
        if self.ensure_ascii is not None and isinstance(self.ensure_ascii, str) and not self.ensure_ascii.strip():
            errors.append("ensure_ascii cannot be blank")
        if self.allow_nan is not None and isinstance(self.allow_nan, str) and not self.allow_nan.strip():
            errors.append("allow_nan cannot be blank")
        if self.default is not None and isinstance(self.default, str) and not self.default.strip():
            errors.append("default cannot be blank")
        return errors

class JSONAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: JSONOptions | None = None) -> None:
        self.options = options or JSONOptions()
        self._connected = False

    def connect(self) -> None:
        errors = self.options.validate()
        if errors:
            raise ValueError("; ".join(errors))
        self._connected = True

    def disconnect(self) -> None:
        self._connected = False

    @property
    def connected(self) -> bool:
        return self._connected

    def describe(self) -> dict[str, Any]:
        return {
            "adapter": "json",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_indent(self, default: Any = None) -> Any:
        value = self.options.indent
        return default if value is None else value

    def set_indent(self, value: Any) -> None:
        self.options.indent = value

    def get_sort_keys(self, default: Any = None) -> Any:
        value = self.options.sort_keys
        return default if value is None else value

    def set_sort_keys(self, value: Any) -> None:
        self.options.sort_keys = value

    def get_ensure_ascii(self, default: Any = None) -> Any:
        value = self.options.ensure_ascii
        return default if value is None else value

    def set_ensure_ascii(self, value: Any) -> None:
        self.options.ensure_ascii = value

    def get_allow_nan(self, default: Any = None) -> Any:
        value = self.options.allow_nan
        return default if value is None else value

    def set_allow_nan(self, value: Any) -> None:
        self.options.allow_nan = value

    def get_default(self, default: Any = None) -> Any:
        value = self.options.default
        return default if value is None else value

    def set_default(self, value: Any) -> None:
        self.options.default = value
