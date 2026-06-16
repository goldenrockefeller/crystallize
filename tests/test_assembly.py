from __future__ import annotations

from dataclasses import dataclass

from crystallize.assemblies.assembly import Assembly
from crystallize.assemblies.registry import AssemblyRegistry
from crystallize.core.agent_turn import AgentEvent, AgentTurn


@dataclass
class FakeTool:
    name: str

    def __call__(self, arguments):
        return {"echo": arguments}


@dataclass
class FakeAgent:
    response: str = "ok"

    def run(self, user_input, tools):
        return AgentTurn(user_input=user_input, events=[AgentEvent(kind="response", name=None, payload={"text": self.response})], response=self.response)


def test_assembly_registry_round_trip() -> None:
    assembly = Assembly(name="null", agent=FakeAgent(), tools=[FakeTool(name="noop")])
    registry = AssemblyRegistry()

    registry.register(assembly)

    assert registry.get("null") == assembly
    assert registry.list() == ["null"]
