"""Stable experiment orchestration."""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from crystallize.assemblies.registry import AssemblyRegistry
from crystallize.core.agent_turn import AgentTurn
from crystallize.evaluation.metrics import Score
from crystallize.evaluation.report_writer import ReportWriter
from crystallize.experiments.experiment import Experiment
from crystallize.experiments.experiment_result import ExperimentResult
from crystallize.storage.paths import ensure_directory
from crystallize.tracing.trace_recorder import TraceRecorder
from crystallize.tracing.trace_writer import TraceWriter


@dataclass
class ExperimentRunner:
    assembly_registry: AssemblyRegistry
    report_writer: ReportWriter | None = None
    trace_writer: TraceWriter | None = None
    trace_recorder: TraceRecorder | None = None
    scorer: Any | None = None
    last_result: ExperimentResult | None = field(default=None, init=False)

    def run(self, experiment: Experiment, benchmark_suite: Any) -> ExperimentResult:
        output_dir = ensure_directory(experiment.output_dir)
        rows: list[dict[str, Any]] = []
        scores: list[Score] = []

        for assembly_name in experiment.assembly_names:
            assembly = self.assembly_registry.get(assembly_name)
            for case in benchmark_suite:
                turn = assembly.agent.run(case.query, assembly.tools)
                row = {
                    "experiment": experiment.name,
                    "assembly": assembly_name,
                    "case_id": case.case_id,
                    "query": case.query,
                    "response": turn.response,
                }

                if self.scorer is not None:
                    scored = self._score_turn(turn, case)
                    if scored is not None:
                        if isinstance(scored, Score):
                            scores.append(scored)
                            row["score"] = scored.value
                        else:
                            score_list = list(scored)
                            scores.extend(score_list)
                            row["scores"] = [score.value for score in score_list]

                rows.append(row)

                if self.trace_recorder is not None:
                    self.trace_recorder.record_turn(assembly_name, case.case_id, turn)

        result = ExperimentResult(experiment_name=experiment.name, rows=rows, scores=scores)
        self.last_result = result

        if self.report_writer is not None:
            self.report_writer.write_jsonl(rows, output_dir / "report.jsonl")
            self.report_writer.write_json(rows, output_dir / "report.json")

        if self.trace_recorder is not None and self.trace_writer is not None:
            self.trace_writer.write_jsonl(self.trace_recorder.snapshot(), output_dir / "traces.jsonl")
            self.trace_writer.write_json(self.trace_recorder.snapshot(), output_dir / "traces.json")

        return result

    def _score_turn(self, turn: AgentTurn, case: Any) -> Score | Iterable[Score] | None:
        if hasattr(self.scorer, "score_case"):
            return self.scorer.score_case(turn, case)
        if callable(self.scorer):
            return self.scorer(turn, case)
        return None
