from __future__ import annotations

import json
from dataclasses import asdict

from crystallize.core.fact_records import FactDelete, FactHit, FactSearch, FactSearchResult, FactWrite, FactWriteResult, StoredFact


def test_fact_records_serialize_cleanly() -> None:
    write = FactWrite(facts=["alpha", "beta"], source="unit-test", reason="seed")
    result = FactWriteResult(stored=[StoredFact(fact_id="f-1", fact="alpha", source="unit-test")])
    search = FactSearch(queries=["alpha"], limit=3)
    hits = FactSearchResult(hits=[FactHit(fact_id="f-1", fact="alpha", score=1.0, source="unit-test")])
    delete = FactDelete(fact_ids=["f-1"], queries=["alpha"], reason="cleanup")

    for record in (write, result, search, hits, delete):
        json.loads(json.dumps(asdict(record)))
