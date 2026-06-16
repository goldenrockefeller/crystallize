"""Generic benchmark case records."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass(frozen=True)
class BenchmarkCase:
    case_id: str
    history: list[str]
    query: str
    expected_answer: str | None = None
    expected_facts: list[str] | None = None
    metadata: dict[str, Any] = field(default_factory=dict)
