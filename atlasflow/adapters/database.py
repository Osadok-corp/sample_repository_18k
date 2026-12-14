"""Configuration and validation helpers for the Database adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class DatabaseOptions:
    driver: Any = None
    host: Any = None
    port: Any = None
    database: Any = None
    pool_size: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "driver": self.driver,
            "host": self.host,
            "port": self.port,
            "database": self.database,
            "pool_size": self.pool_size,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.driver is not None and isinstance(self.driver, str) and not self.driver.strip():
            errors.append("driver cannot be blank")
        if self.host is not None and isinstance(self.host, str) and not self.host.strip():
            errors.append("host cannot be blank")
        if self.port is not None and isinstance(self.port, str) and not self.port.strip():
            errors.append("port cannot be blank")
        if self.database is not None and isinstance(self.database, str) and not self.database.strip():
            errors.append("database cannot be blank")
        if self.pool_size is not None and isinstance(self.pool_size, str) and not self.pool_size.strip():
            errors.append("pool_size cannot be blank")
        return errors

class DatabaseAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: DatabaseOptions | None = None) -> None:
        self.options = options or DatabaseOptions()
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
            "adapter": "database",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_driver(self, default: Any = None) -> Any:
        value = self.options.driver
        return default if value is None else value

    def set_driver(self, value: Any) -> None:
        self.options.driver = value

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

    def get_database(self, default: Any = None) -> Any:
        value = self.options.database
        return default if value is None else value

    def set_database(self, value: Any) -> None:
        self.options.database = value

    def get_pool_size(self, default: Any = None) -> Any:
        value = self.options.pool_size
        return default if value is None else value

    def set_pool_size(self, value: Any) -> None:
        self.options.pool_size = value
