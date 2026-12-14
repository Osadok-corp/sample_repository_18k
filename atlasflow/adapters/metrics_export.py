"""Configuration and validation helpers for the MetricsExport adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class MetricsExportOptions:
    endpoint: Any = None
    namespace: Any = None
    labels: Any = None
    interval: Any = None
    batch_size: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "endpoint": self.endpoint,
            "namespace": self.namespace,
            "labels": self.labels,
            "interval": self.interval,
            "batch_size": self.batch_size,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.endpoint is not None and isinstance(self.endpoint, str) and not self.endpoint.strip():
            errors.append("endpoint cannot be blank")
        if self.namespace is not None and isinstance(self.namespace, str) and not self.namespace.strip():
            errors.append("namespace cannot be blank")
        if self.labels is not None and isinstance(self.labels, str) and not self.labels.strip():
            errors.append("labels cannot be blank")
        if self.interval is not None and isinstance(self.interval, str) and not self.interval.strip():
            errors.append("interval cannot be blank")
        if self.batch_size is not None and isinstance(self.batch_size, str) and not self.batch_size.strip():
            errors.append("batch_size cannot be blank")
        return errors

class MetricsExportAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: MetricsExportOptions | None = None) -> None:
        self.options = options or MetricsExportOptions()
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
            "adapter": "metrics_export",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_endpoint(self, default: Any = None) -> Any:
        value = self.options.endpoint
        return default if value is None else value

    def set_endpoint(self, value: Any) -> None:
        self.options.endpoint = value

    def get_namespace(self, default: Any = None) -> Any:
        value = self.options.namespace
        return default if value is None else value

    def set_namespace(self, value: Any) -> None:
        self.options.namespace = value

    def get_labels(self, default: Any = None) -> Any:
        value = self.options.labels
        return default if value is None else value

    def set_labels(self, value: Any) -> None:
        self.options.labels = value

    def get_interval(self, default: Any = None) -> Any:
        value = self.options.interval
        return default if value is None else value

    def set_interval(self, value: Any) -> None:
        self.options.interval = value

    def get_batch_size(self, default: Any = None) -> Any:
        value = self.options.batch_size
        return default if value is None else value

    def set_batch_size(self, value: Any) -> None:
        self.options.batch_size = value
