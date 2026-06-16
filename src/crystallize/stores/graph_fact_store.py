"""Graph fact store scaffold."""

from __future__ import annotations


class GraphFactStore:
    def remember(self, request):
        raise NotImplementedError("GraphFactStore is scaffolded in this pass.")

    def recall(self, request):
        raise NotImplementedError("GraphFactStore is scaffolded in this pass.")

    def forget(self, request):
        raise NotImplementedError("GraphFactStore is scaffolded in this pass.")

    def clear(self) -> None:
        raise NotImplementedError("GraphFactStore is scaffolded in this pass.")
