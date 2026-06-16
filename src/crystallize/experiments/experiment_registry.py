"""Local registry for experiments."""

from __future__ import annotations

from dataclasses import dataclass, field

from .experiment import Experiment


@dataclass
class ExperimentRegistry:
    experiments: dict[str, Experiment] = field(default_factory=dict)

    def register(self, experiment: Experiment) -> None:
        if experiment.name in self.experiments:
            raise KeyError(f"Experiment already registered: {experiment.name}")
        self.experiments[experiment.name] = experiment

    def get(self, name: str) -> Experiment:
        return self.experiments[name]

    def list(self) -> list[str]:
        return sorted(self.experiments)
