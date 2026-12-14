"""Configuration and validation helpers for the CSV adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class CSVOptions:
    delimiter: Any = None
    quotechar: Any = None
    encoding: Any = None
    header: Any = None
    null_value: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "delimiter": self.delimiter,
            "quotechar": self.quotechar,
            "encoding": self.encoding,
            "header": self.header,
            "null_value": self.null_value,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.delimiter is not None and isinstance(self.delimiter, str) and not self.delimiter.strip():
            errors.append("delimiter cannot be blank")
        if self.quotechar is not None and isinstance(self.quotechar, str) and not self.quotechar.strip():
            errors.append("quotechar cannot be blank")
        if self.encoding is not None and isinstance(self.encoding, str) and not self.encoding.strip():
            errors.append("encoding cannot be blank")
        if self.header is not None and isinstance(self.header, str) and not self.header.strip():
            errors.append("header cannot be blank")
        if self.null_value is not None and isinstance(self.null_value, str) and not self.null_value.strip():
            errors.append("null_value cannot be blank")
        return errors

class CSVAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: CSVOptions | None = None) -> None:
        self.options = options or CSVOptions()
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
            "adapter": "csv",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_delimiter(self, default: Any = None) -> Any:
        value = self.options.delimiter
        return default if value is None else value

    def set_delimiter(self, value: Any) -> None:
        self.options.delimiter = value

    def get_quotechar(self, default: Any = None) -> Any:
        value = self.options.quotechar
        return default if value is None else value

    def set_quotechar(self, value: Any) -> None:
        self.options.quotechar = value

    def get_encoding(self, default: Any = None) -> Any:
        value = self.options.encoding
        return default if value is None else value

    def set_encoding(self, value: Any) -> None:
        self.options.encoding = value

    def get_header(self, default: Any = None) -> Any:
        value = self.options.header
        return default if value is None else value

    def set_header(self, value: Any) -> None:
        self.options.header = value

    def get_null_value(self, default: Any = None) -> Any:
        value = self.options.null_value
        return default if value is None else value

    def set_null_value(self, value: Any) -> None:
        self.options.null_value = value
