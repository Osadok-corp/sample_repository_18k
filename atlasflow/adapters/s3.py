"""Configuration and validation helpers for the ObjectStore adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class ObjectStoreOptions:
    bucket: Any = None
    region: Any = None
    prefix: Any = None
    storage_class: Any = None
    encryption: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "bucket": self.bucket,
            "region": self.region,
            "prefix": self.prefix,
            "storage_class": self.storage_class,
            "encryption": self.encryption,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.bucket is not None and isinstance(self.bucket, str) and not self.bucket.strip():
            errors.append("bucket cannot be blank")
        if self.region is not None and isinstance(self.region, str) and not self.region.strip():
            errors.append("region cannot be blank")
        if self.prefix is not None and isinstance(self.prefix, str) and not self.prefix.strip():
            errors.append("prefix cannot be blank")
        if self.storage_class is not None and isinstance(self.storage_class, str) and not self.storage_class.strip():
            errors.append("storage_class cannot be blank")
        if self.encryption is not None and isinstance(self.encryption, str) and not self.encryption.strip():
            errors.append("encryption cannot be blank")
        return errors

class ObjectStoreAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: ObjectStoreOptions | None = None) -> None:
        self.options = options or ObjectStoreOptions()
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
            "adapter": "s3",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_bucket(self, default: Any = None) -> Any:
        value = self.options.bucket
        return default if value is None else value

    def set_bucket(self, value: Any) -> None:
        self.options.bucket = value

    def get_region(self, default: Any = None) -> Any:
        value = self.options.region
        return default if value is None else value

    def set_region(self, value: Any) -> None:
        self.options.region = value

    def get_prefix(self, default: Any = None) -> Any:
        value = self.options.prefix
        return default if value is None else value

    def set_prefix(self, value: Any) -> None:
        self.options.prefix = value

    def get_storage_class(self, default: Any = None) -> Any:
        value = self.options.storage_class
        return default if value is None else value

    def set_storage_class(self, value: Any) -> None:
        self.options.storage_class = value

    def get_encryption(self, default: Any = None) -> Any:
        value = self.options.encryption
        return default if value is None else value

    def set_encryption(self, value: Any) -> None:
        self.options.encryption = value
