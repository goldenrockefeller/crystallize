"""Local no-memory baseline fact store."""

from __future__ import annotations

from dataclasses import dataclass

from crystallize.core.fact_records import FactDelete, FactDeleteResult, FactSearch, FactSearchResult, FactWrite, FactWriteResult


@dataclass
class NullFactStore:
    def remember(self, request: FactWrite) -> FactWriteResult:
        return FactWriteResult(stored=[])

    def recall(self, request: FactSearch) -> FactSearchResult:
        return FactSearchResult(hits=[])

    def forget(self, request: FactDelete) -> FactDeleteResult:
        return FactDeleteResult(deleted=[])

    def clear(self) -> None:
        return None
