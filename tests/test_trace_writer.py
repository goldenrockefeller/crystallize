from __future__ import annotations

import json

from crystallize.core.agent_turn import AgentEvent, AgentTurn
from crystallize.tracing.trace_writer import TraceWriter


def test_trace_writer_writes_json_and_jsonl(tmp_path) -> None:
    writer = TraceWriter()
    turn = AgentTurn(
        user_input="hello",
        events=[AgentEvent(kind="response", name=None, payload={"text": "done"})],
        response="done",
    )

    json_path = writer.write_json([turn], tmp_path / "traces.json")
    jsonl_path = writer.write_jsonl([turn], tmp_path / "traces.jsonl")

    assert json.loads(json_path.read_text(encoding="utf-8"))[0]["response"] == "done"
    assert json.loads(jsonl_path.read_text(encoding="utf-8").strip())["response"] == "done"
