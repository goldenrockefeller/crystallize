"""Tiny exact-match scorer for infrastructure validation."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from crystallize.benchmarks.benchmark_case import BenchmarkCase
from crystallize.core.agent_turn import AgentTurn

from .metrics import Score


@dataclass(frozen=True)
class ExactMatchScorer:
    name: str = "exact_match"
    normalize_case: bool = True
    strip_whitespace: bool = True

    def score(self, prediction: str, reference: str | None, metadata: dict[str, Any] | None = None) -> Score:
        if reference is None:
            return Score(name=self.name, value=0.0, metadata=metadata or {})

        left = prediction
        right = reference
        if self.strip_whitespace:
            left = left.strip()
            right = right.strip()
        if self.normalize_case:
            left = left.casefold()
            right = right.casefold()
        return Score(name=self.name, value=1.0 if left == right else 0.0, metadata=metadata or {})

    def score_case(self, turn: AgentTurn, case: BenchmarkCase) -> Score:
        return self.score(turn.response, case.expected_answer, metadata={"case_id": case.case_id})
