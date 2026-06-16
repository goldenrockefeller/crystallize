"""Lightweight assembly container."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from crystallize.core.agent import Agent
from crystallize.core.tool import Tool


@dataclass(frozen=True)
class Assembly:
    name: str
    agent: Agent
    tools: list[Tool]
    metadata: dict[str, Any] = field(default_factory=dict)
