"""Benchmark adapter protocol."""

from __future__ import annotations

from pathlib import Path
from typing import Protocol

from .benchmark_suite import BenchmarkSuite


class BenchmarkAdapter(Protocol):
    def load(self, source: str | Path | None = None) -> BenchmarkSuite:
        ...
