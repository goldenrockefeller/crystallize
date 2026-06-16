"""Generic tool definitions and tool-call records."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class Tool(Protocol):
    """Minimal tool interface used for wiring and tests."""

    name: str

    def __call__(self, arguments: dict[str, Any]) -> dict[str, Any]:
        ...


@dataclass(frozen=True)
class ToolCall:
    name: str
    arguments: dict[str, Any]


@dataclass(frozen=True)
class ToolResult:
    name: str
    result: dict[str, Any]
    error: str | None = None
