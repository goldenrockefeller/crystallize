"""Benchmark suite container."""

from __future__ import annotations

from dataclasses import dataclass, field

from .benchmark_case import BenchmarkCase


@dataclass(frozen=True)
class BenchmarkSuite:
    name: str
    cases: list[BenchmarkCase] = field(default_factory=list)

    def __iter__(self):
        return iter(self.cases)

    def __len__(self) -> int:
        return len(self.cases)

    def get_case(self, case_id: str) -> BenchmarkCase:
        for case in self.cases:
            if case.case_id == case_id:
                return case
        raise KeyError(case_id)
