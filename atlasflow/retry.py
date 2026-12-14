"""Retry policies and delay calculation."""
from __future__ import annotations
from dataclasses import dataclass
import random


@dataclass(frozen=True)
class RetryPolicy:
    attempts: int = 1
    base_delay: float = 0.1
    max_delay: float = 5.0
    multiplier: float = 2.0
    jitter: float = 0.0

    def __post_init__(self) -> None:
        if self.attempts < 1:
            raise ValueError("attempts must be at least one")
        if self.base_delay < 0 or self.max_delay < 0:
            raise ValueError("delays cannot be negative")
        if self.multiplier < 1:
            raise ValueError("multiplier must be at least one")
        if not 0 <= self.jitter <= 1:
            raise ValueError("jitter must be between zero and one")

    def delay(self, failed_attempt: int) -> float:
        if failed_attempt < 1:
            raise ValueError("failed_attempt is one-based")
        raw = min(self.max_delay, self.base_delay * self.multiplier ** (failed_attempt - 1))
        if self.jitter:
            raw *= random.uniform(1 - self.jitter, 1 + self.jitter)
        return min(self.max_delay, raw)
