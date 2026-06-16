"""Collect traces in memory during a run."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from crystallize.core.agent_turn import AgentTurn


@dataclass
class TraceRecorder:
    records: list[dict[str, Any]] = field(default_factory=list)

    def record_turn(self, assembly_name: str, case_id: str, turn: AgentTurn) -> None:
        self.records.append(
            {
                "assembly": assembly_name,
                "case_id": case_id,
                "user_input": turn.user_input,
                "response": turn.response,
                "events": [event.__dict__ for event in turn.events],
            }
        )

    def record(self, record: dict[str, Any]) -> None:
        self.records.append(dict(record))

    def snapshot(self) -> list[dict[str, Any]]:
        return [dict(record) for record in self.records]
