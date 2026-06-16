"""Fact store protocol definition."""

from __future__ import annotations

from typing import Protocol

from .fact_records import FactDelete, FactDeleteResult, FactSearch, FactSearchResult, FactWrite, FactWriteResult


class FactStore(Protocol):
    def remember(self, request: FactWrite) -> FactWriteResult:
        ...

    def recall(self, request: FactSearch) -> FactSearchResult:
        ...

    def forget(self, request: FactDelete) -> FactDeleteResult:
        ...

    def clear(self) -> None:
        ...
