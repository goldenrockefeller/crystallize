"""Direct fact store scaffold."""

from __future__ import annotations


class DirectFactStore:
    def remember(self, request):
        raise NotImplementedError("DirectFactStore is scaffolded in this pass.")

    def recall(self, request):
        raise NotImplementedError("DirectFactStore is scaffolded in this pass.")

    def forget(self, request):
        raise NotImplementedError("DirectFactStore is scaffolded in this pass.")

    def clear(self) -> None:
        raise NotImplementedError("DirectFactStore is scaffolded in this pass.")
