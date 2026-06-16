"""Write JSON, JSONL, and CSV reports from rows of dictionaries."""

from __future__ import annotations

import csv
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Iterable

from crystallize.storage.paths import ensure_directory


@dataclass
class ReportWriter:
    def write_json(self, rows: Iterable[dict[str, Any]], output_path: str | Path) -> Path:
        path = Path(output_path)
        ensure_directory(path.parent)
        path.write_text(json.dumps(list(rows), indent=2, ensure_ascii=False), encoding="utf-8")
        return path

    def write_jsonl(self, rows: Iterable[dict[str, Any]], output_path: str | Path) -> Path:
        path = Path(output_path)
        ensure_directory(path.parent)
        with path.open("w", encoding="utf-8", newline="") as handle:
            for row in rows:
                handle.write(json.dumps(row, ensure_ascii=False))
                handle.write("\n")
        return path

    def write_csv(self, rows: Iterable[dict[str, Any]], output_path: str | Path) -> Path:
        path = Path(output_path)
        ensure_directory(path.parent)
        row_list = list(rows)
        fieldnames = sorted({key for row in row_list for key in row}) if row_list else []
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=fieldnames)
            writer.writeheader()
            for row in row_list:
                writer.writerow(row)
        return path

    def write(self, rows: Iterable[dict[str, Any]], output_path: str | Path) -> Path:
        path = Path(output_path)
        if path.suffix == ".jsonl":
            return self.write_jsonl(rows, path)
        if path.suffix == ".csv":
            return self.write_csv(rows, path)
        return self.write_json(rows, path)
