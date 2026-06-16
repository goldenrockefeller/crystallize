"""Adapter scaffold for LongMemEval, a long-context memory benchmark."""

from __future__ import annotations


class LongMemEvalAdapter:
    def load(self, source=None):
        raise NotImplementedError("LongMemEval adapter is scaffolded in this pass.")
