"""Adapter scaffold for MemoryBench, a memory-centric benchmark suite."""

from __future__ import annotations


class MemoryBenchAdapter:
    def load(self, source=None):
        raise NotImplementedError("MemoryBench adapter is scaffolded in this pass.")
