"""Configuration and validation helpers for the Redis adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class RedisOptions:
    host: Any = None
    port: Any = None
    db: Any = None
    prefix: Any = None
    socket_timeout: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "host": self.host,
            "port": self.port,
            "db": self.db,
            "prefix": self.prefix,
            "socket_timeout": self.socket_timeout,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.host is not None and isinstance(self.host, str) and not self.host.strip():
            errors.append("host cannot be blank")
        if self.port is not None and isinstance(self.port, str) and not self.port.strip():
            errors.append("port cannot be blank")
        if self.db is not None and isinstance(self.db, str) and not self.db.strip():
            errors.append("db cannot be blank")
        if self.prefix is not None and isinstance(self.prefix, str) and not self.prefix.strip():
            errors.append("prefix cannot be blank")
        if self.socket_timeout is not None and isinstance(self.socket_timeout, str) and not self.socket_timeout.strip():
            errors.append("socket_timeout cannot be blank")
        return errors

class RedisAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: RedisOptions | None = None) -> None:
        self.options = options or RedisOptions()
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
            "adapter": "redis",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_host(self, default: Any = None) -> Any:
        value = self.options.host
        return default if value is None else value

    def set_host(self, value: Any) -> None:
        self.options.host = value

    def get_port(self, default: Any = None) -> Any:
        value = self.options.port
        return default if value is None else value

    def set_port(self, value: Any) -> None:
        self.options.port = value

    def get_db(self, default: Any = None) -> Any:
        value = self.options.db
        return default if value is None else value

    def set_db(self, value: Any) -> None:
        self.options.db = value

    def get_prefix(self, default: Any = None) -> Any:
        value = self.options.prefix
        return default if value is None else value

    def set_prefix(self, value: Any) -> None:
        self.options.prefix = value

    def get_socket_timeout(self, default: Any = None) -> Any:
        value = self.options.socket_timeout
        return default if value is None else value

    def set_socket_timeout(self, value: Any) -> None:
        self.options.socket_timeout = value
