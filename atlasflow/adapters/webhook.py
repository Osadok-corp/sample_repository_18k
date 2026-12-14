"""Configuration and validation helpers for the Webhook adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class WebhookOptions:
    url: Any = None
    secret: Any = None
    headers: Any = None
    events: Any = None
    timeout: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "url": self.url,
            "secret": self.secret,
            "headers": self.headers,
            "events": self.events,
            "timeout": self.timeout,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.url is not None and isinstance(self.url, str) and not self.url.strip():
            errors.append("url cannot be blank")
        if self.secret is not None and isinstance(self.secret, str) and not self.secret.strip():
            errors.append("secret cannot be blank")
        if self.headers is not None and isinstance(self.headers, str) and not self.headers.strip():
            errors.append("headers cannot be blank")
        if self.events is not None and isinstance(self.events, str) and not self.events.strip():
            errors.append("events cannot be blank")
        if self.timeout is not None and isinstance(self.timeout, str) and not self.timeout.strip():
            errors.append("timeout cannot be blank")
        return errors

class WebhookAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: WebhookOptions | None = None) -> None:
        self.options = options or WebhookOptions()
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
            "adapter": "webhook",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_url(self, default: Any = None) -> Any:
        value = self.options.url
        return default if value is None else value

    def set_url(self, value: Any) -> None:
        self.options.url = value

    def get_secret(self, default: Any = None) -> Any:
        value = self.options.secret
        return default if value is None else value

    def set_secret(self, value: Any) -> None:
        self.options.secret = value

    def get_headers(self, default: Any = None) -> Any:
        value = self.options.headers
        return default if value is None else value

    def set_headers(self, value: Any) -> None:
        self.options.headers = value

    def get_events(self, default: Any = None) -> Any:
        value = self.options.events
        return default if value is None else value

    def set_events(self, value: Any) -> None:
        self.options.events = value

    def get_timeout(self, default: Any = None) -> Any:
        value = self.options.timeout
        return default if value is None else value

    def set_timeout(self, value: Any) -> None:
        self.options.timeout = value
