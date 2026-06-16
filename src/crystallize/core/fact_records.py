"""Text-first fact request and result records."""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class FactWrite:
    facts: list[str]
    source: str | None = None
    reason: str | None = None


@dataclass(frozen=True)
class StoredFact:
    fact_id: str
    fact: str
    source: str | None = None


@dataclass(frozen=True)
class FactWriteResult:
    stored: list[StoredFact]
    skipped: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class FactSearch:
    queries: list[str]
    limit: int = 10


@dataclass(frozen=True)
class FactHit:
    fact_id: str
    fact: str
    score: float | None = None
    source: str | None = None


@dataclass(frozen=True)
class FactSearchResult:
    hits: list[FactHit]


@dataclass(frozen=True)
class FactDelete:
    fact_ids: list[str] = field(default_factory=list)
    queries: list[str] = field(default_factory=list)
    reason: str | None = None


@dataclass(frozen=True)
class FactDeleteResult:
    deleted: list[StoredFact]
    skipped: list[str] = field(default_factory=list)
