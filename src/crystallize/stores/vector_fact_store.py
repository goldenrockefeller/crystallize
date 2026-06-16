"""Vector fact store scaffold."""

from __future__ import annotations


class VectorFactStore:
    def remember(self, request):
        raise NotImplementedError("VectorFactStore is scaffolded in this pass.")

    def recall(self, request):
        raise NotImplementedError("VectorFactStore is scaffolded in this pass.")

    def forget(self, request):
        raise NotImplementedError("VectorFactStore is scaffolded in this pass.")

    def clear(self) -> None:
        raise NotImplementedError("VectorFactStore is scaffolded in this pass.")
