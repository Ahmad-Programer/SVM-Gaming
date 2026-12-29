"""Shared input event contract for hand, voice, and system input sources."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import math
import time


class ActionType(str, Enum):
    """How a recognized input should affect a mapped game control."""

    DOWN = "down"
    UP = "up"
    TAP = "tap"


@dataclass(frozen=True, slots=True)
class InputEvent:
    """One normalized recognition event.

    Attributes:
        source: Origin of the event, for example "hand", "voice", or "system".
        name: Recognized gesture, voice command, or system event name.
        confidence: Recognition confidence in the inclusive range 0.0 to 1.0.
        action_type: Requested control behavior: down, up, or tap.
        timestamp: Unix timestamp in seconds. Defaults to the creation time.
    """

    source: str
    name: str
    confidence: float
    action_type: ActionType
    timestamp: float = field(default_factory=time.time)

    def __post_init__(self) -> None:
        """Reject malformed events before they reach the control layer."""
        if not self.source.strip():
            raise ValueError("source must not be empty")

        if not self.name.strip():
            raise ValueError("name must not be empty")

        if not math.isfinite(self.confidence) or not 0.0 <= self.confidence <= 1.0:
            raise ValueError("confidence must be a finite number between 0.0 and 1.0")

        if not isinstance(self.action_type, ActionType):
            raise TypeError("action_type must be an ActionType value")

        if not math.isfinite(self.timestamp) or self.timestamp <= 0:
            raise ValueError("timestamp must be a positive finite Unix timestamp")
