"""Unit tests for the shared input event contract."""

import pytest

from core.events import ActionType, InputEvent


def test_event_stores_required_fields_and_generates_timestamp() -> None:
    event = InputEvent(
        source="voice",
        name="jump",
        confidence=0.91,
        action_type=ActionType.TAP,
    )

    assert event.source == "voice"
    assert event.name == "jump"
    assert event.confidence == 0.91
    assert event.action_type is ActionType.TAP
    assert event.timestamp > 0


@pytest.mark.parametrize("confidence", [-0.1, 1.1, float("nan"), float("inf")])
def test_event_rejects_invalid_confidence(confidence: float) -> None:
    with pytest.raises(ValueError):
        InputEvent("hand", "Victory", confidence, ActionType.TAP)


@pytest.mark.parametrize(
    ("source", "name"),
    [("", "Victory"), ("hand", ""), ("   ", "jump")],
)
def test_event_rejects_empty_source_or_name(source: str, name: str) -> None:
    with pytest.raises(ValueError):
        InputEvent(source, name, 0.8, ActionType.DOWN)


def test_event_requires_action_type_enum() -> None:
    with pytest.raises(TypeError):
        InputEvent("hand", "Victory", 0.8, "tap")  # type: ignore[arg-type]


def test_event_is_immutable() -> None:
    event = InputEvent("hand", "Victory", 0.8, ActionType.TAP)

    with pytest.raises(AttributeError):
        event.name = "Fist"  # type: ignore[misc]
