"""Run multiple agents side-by-side on the same input."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field
from typing import Any

from crystallize.core.agent_turn import AgentTurn
from crystallize.core.tool import Tool


@dataclass
class AgentAggregator:
    agents: Mapping[str, Any] | Sequence[tuple[str, Any]]
    last_turns: dict[str, AgentTurn] = field(default_factory=dict)

    def __post_init__(self) -> None:
        if not isinstance(self.agents, Mapping):
            self.agents = dict(self.agents)

    def run(self, user_input: str, tools: Sequence[Tool]) -> dict[str, AgentTurn]:
        turns: dict[str, AgentTurn] = {}
        for name, agent in self.agents.items():
            turns[name] = agent.run(user_input, tools)
        self.last_turns = turns
        return turns
