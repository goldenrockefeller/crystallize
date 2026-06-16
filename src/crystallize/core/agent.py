"""Agent protocol definition."""

from __future__ import annotations

from typing import Protocol, Sequence

from .agent_turn import AgentTurn
from .tool import Tool


class Agent(Protocol):
    def run(self, user_input: str, tools: Sequence[Tool]) -> AgentTurn:
        ...
