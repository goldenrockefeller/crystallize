from __future__ import annotations

import json
from dataclasses import asdict

from crystallize.core.tool import ToolCall, ToolResult


def test_tool_records_serialize_cleanly() -> None:
    call = ToolCall(name="remember_facts", arguments={"facts": ["alpha"]})
    result = ToolResult(name="remember_facts", result={"stored": []}, error=None)

    for record in (call, result):
        json.loads(json.dumps(asdict(record)))
