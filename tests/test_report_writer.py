from __future__ import annotations

import json

from crystallize.evaluation.report_writer import ReportWriter


def test_report_writer_writes_json_jsonl_and_csv(tmp_path) -> None:
    writer = ReportWriter()
    rows = [{"case_id": "case-1", "response": "answer", "score": 1.0}]

    json_path = writer.write_json(rows, tmp_path / "report.json")
    jsonl_path = writer.write_jsonl(rows, tmp_path / "report.jsonl")
    csv_path = writer.write_csv(rows, tmp_path / "report.csv")

    assert json.loads(json_path.read_text(encoding="utf-8")) == rows
    assert jsonl_path.read_text(encoding="utf-8").strip() == json.dumps(rows[0], ensure_ascii=False)
    assert csv_path.exists()
