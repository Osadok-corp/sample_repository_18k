"""Configuration and validation helpers for the Archive adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class ArchiveOptions:
    format: Any = None
    compression: Any = None
    level: Any = None
    preserve_paths: Any = None
    password: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "format": self.format,
            "compression": self.compression,
            "level": self.level,
            "preserve_paths": self.preserve_paths,
            "password": self.password,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.format is not None and isinstance(self.format, str) and not self.format.strip():
            errors.append("format cannot be blank")
        if self.compression is not None and isinstance(self.compression, str) and not self.compression.strip():
            errors.append("compression cannot be blank")
        if self.level is not None and isinstance(self.level, str) and not self.level.strip():
            errors.append("level cannot be blank")
        if self.preserve_paths is not None and isinstance(self.preserve_paths, str) and not self.preserve_paths.strip():
            errors.append("preserve_paths cannot be blank")
        if self.password is not None and isinstance(self.password, str) and not self.password.strip():
            errors.append("password cannot be blank")
        return errors

class ArchiveAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: ArchiveOptions | None = None) -> None:
        self.options = options or ArchiveOptions()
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
            "adapter": "archive",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_format(self, default: Any = None) -> Any:
        value = self.options.format
        return default if value is None else value

    def set_format(self, value: Any) -> None:
        self.options.format = value

    def get_compression(self, default: Any = None) -> Any:
        value = self.options.compression
        return default if value is None else value

    def set_compression(self, value: Any) -> None:
        self.options.compression = value

    def get_level(self, default: Any = None) -> Any:
        value = self.options.level
        return default if value is None else value

    def set_level(self, value: Any) -> None:
        self.options.level = value

    def get_preserve_paths(self, default: Any = None) -> Any:
        value = self.options.preserve_paths
        return default if value is None else value

    def set_preserve_paths(self, value: Any) -> None:
        self.options.preserve_paths = value

    def get_password(self, default: Any = None) -> Any:
        value = self.options.password
        return default if value is None else value

    def set_password(self, value: Any) -> None:
        self.options.password = value
