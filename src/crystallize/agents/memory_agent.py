"""Invariant decision-loop shell for agent execution."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any

from crystallize.core.agent_turn import AgentEvent, AgentTurn
from crystallize.core.model_client import ModelClient
from crystallize.core.tool import Tool, ToolCall, ToolResult


@dataclass
class MemoryAgent:
    model_client: ModelClient | None = None
    fallback_response: str = "No model client configured."

    def run(self, user_input: str, tools: Sequence[Tool]) -> AgentTurn:
        if self.model_client is None:
            return AgentTurn(
                user_input=user_input,
                events=[AgentEvent(kind="note", name=None, payload={"message": self.fallback_response})],
                response=self.fallback_response,
            )

        outcome = self.model_client.run(user_input, tools)
        return self._coerce_turn(user_input, outcome)

    def _coerce_turn(self, user_input: str, outcome: Any) -> AgentTurn:
        if isinstance(outcome, AgentTurn):
            return outcome

        if isinstance(outcome, str):
            return AgentTurn(
                user_input=user_input,
                events=[AgentEvent(kind="response", name=None, payload={"text": outcome})],
                response=outcome,
            )

        if isinstance(outcome, Mapping):
            events = self._coerce_events(outcome.get("events", []))
            response = str(outcome.get("response", ""))
            if not response and events:
                response = self._derive_response(events)
            return AgentTurn(user_input=user_input, events=events, response=response)

        response = str(outcome)
        return AgentTurn(
            user_input=user_input,
            events=[AgentEvent(kind="response", name=None, payload={"text": response})],
            response=response,
        )

    def _coerce_events(self, raw_events: Any) -> list[AgentEvent]:
        events: list[AgentEvent] = []
        for item in raw_events:
            if isinstance(item, AgentEvent):
                events.append(item)
                continue
            if isinstance(item, ToolCall):
                events.append(AgentEvent(kind="tool_call", name=item.name, payload={"arguments": item.arguments}))
                continue
            if isinstance(item, ToolResult):
                events.append(
                    AgentEvent(
                        kind="tool_result",
                        name=item.name,
                        payload={"result": item.result, "error": item.error},
                    )
                )
                continue
            if isinstance(item, Mapping):
                kind = str(item.get("kind", "note"))
                name = item.get("name")
                payload = dict(item.get("payload", {}))
                events.append(AgentEvent(kind=kind, name=name, payload=payload))
                continue
            events.append(AgentEvent(kind="note", name=None, payload={"value": item}))
        return events

    def _derive_response(self, events: Sequence[AgentEvent]) -> str:
        for event in reversed(events):
            if event.kind == "response":
                text = event.payload.get("text")
                if text is not None:
                    return str(text)
        return ""
