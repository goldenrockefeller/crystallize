"""CLI entry point for running registered experiments."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from crystallize.assemblies.registry import AssemblyRegistry  # noqa: E402
from crystallize.benchmarks.benchmark_suite import BenchmarkSuite  # noqa: E402
from crystallize.experiments.experiment import Experiment  # noqa: E402
from crystallize.experiments.experiment_registry import ExperimentRegistry  # noqa: E402
from crystallize.experiments.experiment_runner import ExperimentRunner  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run a registered crystallize experiment.")
    parser.add_argument("experiment_name", help="Name of the registered experiment to run.")
    parser.add_argument("--output-dir", default=str(ROOT / "runs"), help="Base directory for experiment outputs.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    experiment_registry = ExperimentRegistry()
    if args.experiment_name not in experiment_registry.experiments:
        parser.error(f"Unknown experiment: {args.experiment_name}")

    experiment = experiment_registry.get(args.experiment_name)
    assembly_registry = AssemblyRegistry()
    benchmark_suite = BenchmarkSuite(name=experiment.benchmark_name)
    runner = ExperimentRunner(assembly_registry=assembly_registry)
    runner.run(experiment, benchmark_suite)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
