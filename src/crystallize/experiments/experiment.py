"""Experiment record definitions."""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class Experiment:
    name: str
    assembly_names: list[str]
    benchmark_name: str
    output_dir: Path
    metadata: dict[str, Any] = field(default_factory=dict)
