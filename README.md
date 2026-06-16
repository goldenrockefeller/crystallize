# Crystallize

Crystallize is scaffold-first: this first pass sets up stable contracts, registries, traces, reports, and local baseline stores without committing to graph memory, vector search, model prompting, or benchmark parsing.

The first comparison target is fact storage and retrieval, not agent reasoning. Existing memory benchmarks such as LongMemEval, LoCoMo, MemoryBench, StructMemEval, and EverMemBench are intended targets, but their adapters are still scaffolds.

What is implemented in this pass:

- stable record types for facts, tool calls, agent turns, benchmark cases, experiments, and scores
- local null-memory baselines and registry objects
- report, JSONL, and trace writers
- a minimal experiment runner shell
- scaffold modules for graph/vector/oracle/hybrid stores and benchmark adapters

What is intentionally not implemented yet:

- graph schema or traversal
- vector indexing or ranking
- model providers or prompting policy
- benchmark dataset parsing
- example-only code files or directories

Run the test suite with `pytest` after installing the package in editable mode or by running the tools from this workspace with `src` on `PYTHONPATH`.

