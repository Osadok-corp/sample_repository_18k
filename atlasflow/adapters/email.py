"""Configuration and validation helpers for the Email adapter."""
from __future__ import annotations
from dataclasses import dataclass, field
from typing import Any

@dataclass
class EmailOptions:
    sender: Any = None
    recipient: Any = None
    subject: Any = None
    template: Any = None
    attachments: Any = None

    def as_dict(self) -> dict[str, Any]:
        return {
            "sender": self.sender,
            "recipient": self.recipient,
            "subject": self.subject,
            "template": self.template,
            "attachments": self.attachments,
        }

    def validate(self) -> list[str]:
        errors: list[str] = []
        if self.sender is not None and isinstance(self.sender, str) and not self.sender.strip():
            errors.append("sender cannot be blank")
        if self.recipient is not None and isinstance(self.recipient, str) and not self.recipient.strip():
            errors.append("recipient cannot be blank")
        if self.subject is not None and isinstance(self.subject, str) and not self.subject.strip():
            errors.append("subject cannot be blank")
        if self.template is not None and isinstance(self.template, str) and not self.template.strip():
            errors.append("template cannot be blank")
        if self.attachments is not None and isinstance(self.attachments, str) and not self.attachments.strip():
            errors.append("attachments cannot be blank")
        return errors

class EmailAdapter:
    """Small adapter facade; network or file I/O is supplied by callers."""
    def __init__(self, options: EmailOptions | None = None) -> None:
        self.options = options or EmailOptions()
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
            "adapter": "email",
            "connected": self.connected,
            "options": self.options.as_dict(),
        }

    def get_sender(self, default: Any = None) -> Any:
        value = self.options.sender
        return default if value is None else value

    def set_sender(self, value: Any) -> None:
        self.options.sender = value

    def get_recipient(self, default: Any = None) -> Any:
        value = self.options.recipient
        return default if value is None else value

    def set_recipient(self, value: Any) -> None:
        self.options.recipient = value

    def get_subject(self, default: Any = None) -> Any:
        value = self.options.subject
        return default if value is None else value

    def set_subject(self, value: Any) -> None:
        self.options.subject = value

    def get_template(self, default: Any = None) -> Any:
        value = self.options.template
        return default if value is None else value

    def set_template(self, value: Any) -> None:
        self.options.template = value

    def get_attachments(self, default: Any = None) -> Any:
        value = self.options.attachments
        return default if value is None else value

    def set_attachments(self, value: Any) -> None:
        self.options.attachments = value
