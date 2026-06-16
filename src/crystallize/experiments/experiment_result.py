"""Experiment result records."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from crystallize.evaluation.metrics import Score


@dataclass(frozen=True)
class ExperimentResult:
    experiment_name: str
    rows: list[dict[str, Any]]
    scores: list[Score] = field(default_factory=list)
    metadata: dict[str, Any] = field(default_factory=dict)
