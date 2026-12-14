"""Configuration and validation helpers for the Parquet adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class ParquetOptions:
    compression: Any = None
    row_group_size: Any = None
    columns: Any = None
    schema: Any = None
    metadata: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "compression": self.compression,
            "row_group_size": self.row_group_size,
            "columns": self.columns,
            "schema": self.schema,
            "metadata": self.metadata,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.compression is not None and isinstance(self.compression, str) and not self.compression.strip():
            errors.append("compression cannot be blank")
        if self.row_group_size is not None and isinstance(self.row_group_size, str) and not self.row_group_size.strip():
            errors.append("row_group_size cannot be blank")
        if self.columns is not None and isinstance(self.columns, str) and not self.columns.strip():
            errors.append("columns cannot be blank")
        if self.schema is not None and isinstance(self.schema, str) and not self.schema.strip():
            errors.append("schema cannot be blank")
        if self.metadata is not None and isinstance(self.metadata, str) and not self.metadata.strip():
            errors.append("metadata cannot be blank")
        return errors

class ParquetAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: ParquetOptions | None = None) -> None:
        self.options = options or ParquetOptions()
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
            "adapter": "parquet",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_compression(self, default: Any = None) -> Any:
        value = self.options.compression
        return default if value is None else value

    def set_compression(self, value: Any) -> None:
        self.options.compression = value

    def get_row_group_size(self, default: Any = None) -> Any:
        value = self.options.row_group_size
        return default if value is None else value

    def set_row_group_size(self, value: Any) -> None:
        self.options.row_group_size = value

    def get_columns(self, default: Any = None) -> Any:
        value = self.options.columns
        return default if value is None else value

    def set_columns(self, value: Any) -> None:
        self.options.columns = value

    def get_schema(self, default: Any = None) -> Any:
        value = self.options.schema
        return default if value is None else value

    def set_schema(self, value: Any) -> None:
        self.options.schema = value

    def get_metadata(self, default: Any = None) -> Any:
        value = self.options.metadata
        return default if value is None else value

    def set_metadata(self, value: Any) -> None:
        self.options.metadata = value
