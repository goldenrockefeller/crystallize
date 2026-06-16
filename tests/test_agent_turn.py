from __future__ import annotations

import json
from dataclasses import asdict

from crystallize.core.agent_turn import AgentEvent, AgentTurn


def test_agent_turn_serialize_cleanly() -> None:
    turn = AgentTurn(
        user_input="hello",
        events=[AgentEvent(kind="note", name=None, payload={"message": "started"})],
        response="done",
    )

    json.loads(json.dumps(asdict(turn)))
