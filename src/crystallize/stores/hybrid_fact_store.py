"""Hybrid fact store scaffold."""

from __future__ import annotations


class HybridFactStore:
    def remember(self, request):
        raise NotImplementedError("HybridFactStore is scaffolded in this pass.")

    def recall(self, request):
        raise NotImplementedError("HybridFactStore is scaffolded in this pass.")

    def forget(self, request):
        raise NotImplementedError("HybridFactStore is scaffolded in this pass.")

    def clear(self) -> None:
        raise NotImplementedError("HybridFactStore is scaffolded in this pass.")
