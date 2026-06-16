from __future__ import annotations

from dataclasses import dataclass

from crystallize.assemblies.assembly import Assembly
from crystallize.assemblies.registry import AssemblyRegistry
from crystallize.benchmarks.benchmark_case import BenchmarkCase
from crystallize.benchmarks.benchmark_suite import BenchmarkSuite
from crystallize.core.agent_turn import AgentEvent, AgentTurn
from crystallize.evaluation.exact_match_scorer import ExactMatchScorer
from crystallize.evaluation.report_writer import ReportWriter
from crystallize.experiments.experiment import Experiment
from crystallize.experiments.experiment_runner import ExperimentRunner
from crystallize.storage.paths import ensure_directory
from crystallize.tracing.trace_recorder import TraceRecorder
from crystallize.tracing.trace_writer import TraceWriter


@dataclass
class FakeTool:
    name: str

    def __call__(self, arguments):
        return {"echo": arguments}


@dataclass
class FakeAgent:
    response: str = "answer"

    def run(self, user_input, tools):
        return AgentTurn(
            user_input=user_input,
            events=[AgentEvent(kind="response", name=None, payload={"text": self.response})],
            response=self.response,
        )


def test_experiment_runner_writes_rows_and_traces(tmp_path) -> None:
    output_dir = ensure_directory(tmp_path / "output")
    registry = AssemblyRegistry()
    registry.register(Assembly(name="fake", agent=FakeAgent(), tools=[FakeTool(name="noop")]))

    suite = BenchmarkSuite(
        name="demo",
        cases=[BenchmarkCase(case_id="case-1", history=["hello"], query="what is the answer?", expected_answer="answer")],
    )
    experiment = Experiment(name="exp-1", assembly_names=["fake"], benchmark_name="demo", output_dir=output_dir)

    recorder = TraceRecorder()
    runner = ExperimentRunner(
        assembly_registry=registry,
        report_writer=ReportWriter(),
        trace_writer=TraceWriter(),
        trace_recorder=recorder,
        scorer=ExactMatchScorer(),
    )

    result = runner.run(experiment, suite)

    assert result.experiment_name == "exp-1"
    assert result.rows[0]["response"] == "answer"
    assert result.scores[0].value == 1.0
    assert (output_dir / "report.json").exists()
    assert (output_dir / "report.jsonl").exists()
    assert (output_dir / "traces.json").exists()
    assert (output_dir / "traces.jsonl").exists()
