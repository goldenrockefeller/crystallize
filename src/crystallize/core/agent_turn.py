"""Traceable agent-turn records."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal


@dataclass(frozen=True)
class AgentEvent:
    kind: Literal["tool_call", "tool_result", "response", "note"]
    name: str | None
    payload: dict[str, Any]


@dataclass(frozen=True)
class AgentTurn:
    user_input: str
    events: list[AgentEvent]
    response: str
