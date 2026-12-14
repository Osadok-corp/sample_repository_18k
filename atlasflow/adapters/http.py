"""Configuration and validation helpers for the HTTP adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class HTTPOptions:
    method: Any = None
    headers: Any = None
    timeout: Any = None
    retries: Any = None
    verify: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "method": self.method,
            "headers": self.headers,
            "timeout": self.timeout,
            "retries": self.retries,
            "verify": self.verify,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.method is not None and isinstance(self.method, str) and not self.method.strip():
            errors.append("method cannot be blank")
        if self.headers is not None and isinstance(self.headers, str) and not self.headers.strip():
            errors.append("headers cannot be blank")
        if self.timeout is not None and isinstance(self.timeout, str) and not self.timeout.strip():
            errors.append("timeout cannot be blank")
        if self.retries is not None and isinstance(self.retries, str) and not self.retries.strip():
            errors.append("retries cannot be blank")
        if self.verify is not None and isinstance(self.verify, str) and not self.verify.strip():
            errors.append("verify cannot be blank")
        return errors

class HTTPAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: HTTPOptions | None = None) -> None:
        self.options = options or HTTPOptions()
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
            "adapter": "http",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_method(self, default: Any = None) -> Any:
        value = self.options.method
        return default if value is None else value

    def set_method(self, value: Any) -> None:
        self.options.method = value

    def get_headers(self, default: Any = None) -> Any:
        value = self.options.headers
        return default if value is None else value

    def set_headers(self, value: Any) -> None:
        self.options.headers = value

    def get_timeout(self, default: Any = None) -> Any:
        value = self.options.timeout
        return default if value is None else value

    def set_timeout(self, value: Any) -> None:
        self.options.timeout = value

    def get_retries(self, default: Any = None) -> Any:
        value = self.options.retries
        return default if value is None else value

    def set_retries(self, value: Any) -> None:
        self.options.retries = value

    def get_verify(self, default: Any = None) -> Any:
        value = self.options.verify
        return default if value is None else value

    def set_verify(self, value: Any) -> None:
        self.options.verify = value
