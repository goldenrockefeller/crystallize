"""Write agent turns and traces as JSON or JSONL."""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

from crystallize.core.agent_turn import AgentTurn
from crystallize.storage.paths import ensure_directory


@dataclass
class TraceWriter:
    def write_json(self, records: Iterable[dict[str, Any] | AgentTurn], output_path: str | Path) -> Path:
        path = Path(output_path)
        ensure_directory(path.parent)
        path.write_text(json.dumps([self._coerce(record) for record in records], indent=2, ensure_ascii=False), encoding="utf-8")
        return path

    def write_jsonl(self, records: Iterable[dict[str, Any] | AgentTurn], output_path: str | Path) -> Path:
        path = Path(output_path)
        ensure_directory(path.parent)
        with path.open("w", encoding="utf-8", newline="") as handle:
            for record in records:
                handle.write(json.dumps(self._coerce(record), ensure_ascii=False))
                handle.write("\n")
        return path

    def _coerce(self, record: dict[str, Any] | AgentTurn) -> dict[str, Any]:
        if isinstance(record, AgentTurn):
            return {
                "user_input": record.user_input,
                "response": record.response,
                "events": [event.__dict__ for event in record.events],
            }
        return dict(record)
