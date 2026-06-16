"""Oracle fact store scaffold."""

from __future__ import annotations


class OracleFactStore:
    def remember(self, request):
        raise NotImplementedError("OracleFactStore is scaffolded in this pass.")

    def recall(self, request):
        raise NotImplementedError("OracleFactStore is scaffolded in this pass.")

    def forget(self, request):
        raise NotImplementedError("OracleFactStore is scaffolded in this pass.")

    def clear(self) -> None:
        raise NotImplementedError("OracleFactStore is scaffolded in this pass.")
