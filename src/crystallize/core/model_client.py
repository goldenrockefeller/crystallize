"""Model client protocol definition."""

from __future__ import annotations

from typing import Any, Protocol, Sequence

from .tool import Tool


class ModelClient(Protocol):
    def run(self, user_input: str, tools: Sequence[Tool]) -> Any:
        ...
