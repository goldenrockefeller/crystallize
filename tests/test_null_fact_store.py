from __future__ import annotations

from crystallize.core.fact_records import FactDelete, FactSearch, FactWrite
from crystallize.stores.null_fact_store import NullFactStore


def test_null_fact_store_is_empty_baseline() -> None:
    store = NullFactStore()

    write_result = store.remember(FactWrite(facts=["alpha"]))
    search_result = store.recall(FactSearch(queries=["alpha"]))
    delete_result = store.forget(FactDelete(fact_ids=["f-1"]))

    assert write_result.stored == []
    assert search_result.hits == []
    assert delete_result.deleted == []

    store.clear()
