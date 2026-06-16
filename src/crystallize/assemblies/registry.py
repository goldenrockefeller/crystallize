"""Local registry for named assemblies."""

from __future__ import annotations

from dataclasses import dataclass, field

from .assembly import Assembly


@dataclass
class AssemblyRegistry:
    assemblies: dict[str, Assembly] = field(default_factory=dict)

    def register(self, assembly: Assembly) -> None:
        if assembly.name in self.assemblies:
            raise KeyError(f"Assembly already registered: {assembly.name}")
        self.assemblies[assembly.name] = assembly

    def get(self, name: str) -> Assembly:
        return self.assemblies[name]

    def list(self) -> list[str]:
        return sorted(self.assemblies)
