"""Configuration and validation helpers for the Slack adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class SlackOptions:
    channel: Any = None
    username: Any = None
    icon: Any = None
    thread_ts: Any = None
    blocks: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "channel": self.channel,
            "username": self.username,
            "icon": self.icon,
            "thread_ts": self.thread_ts,
            "blocks": self.blocks,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.channel is not None and isinstance(self.channel, str) and not self.channel.strip():
            errors.append("channel cannot be blank")
        if self.username is not None and isinstance(self.username, str) and not self.username.strip():
            errors.append("username cannot be blank")
        if self.icon is not None and isinstance(self.icon, str) and not self.icon.strip():
            errors.append("icon cannot be blank")
        if self.thread_ts is not None and isinstance(self.thread_ts, str) and not self.thread_ts.strip():
            errors.append("thread_ts cannot be blank")
        if self.blocks is not None and isinstance(self.blocks, str) and not self.blocks.strip():
            errors.append("blocks cannot be blank")
        return errors

class SlackAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: SlackOptions | None = None) -> None:
        self.options = options or SlackOptions()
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
            "adapter": "slack",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_channel(self, default: Any = None) -> Any:
        value = self.options.channel
        return default if value is None else value

    def set_channel(self, value: Any) -> None:
        self.options.channel = value

    def get_username(self, default: Any = None) -> Any:
        value = self.options.username
        return default if value is None else value

    def set_username(self, value: Any) -> None:
        self.options.username = value

    def get_icon(self, default: Any = None) -> Any:
        value = self.options.icon
        return default if value is None else value

    def set_icon(self, value: Any) -> None:
        self.options.icon = value

    def get_thread_ts(self, default: Any = None) -> Any:
        value = self.options.thread_ts
        return default if value is None else value

    def set_thread_ts(self, value: Any) -> None:
        self.options.thread_ts = value

    def get_blocks(self, default: Any = None) -> Any:
        value = self.options.blocks
        return default if value is None else value

    def set_blocks(self, value: Any) -> None:
        self.options.blocks = value
