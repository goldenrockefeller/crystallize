"""Helpers for creating output directories."""

from __future__ import annotations

from pathlib import Path


def ensure_directory(path: str | Path) -> Path:
    directory = Path(path)
    directory.mkdir(parents=True, exist_ok=True)
    return directory


def experiment_directory(base_dir: str | Path, experiment_name: str) -> Path:
    return ensure_directory(Path(base_dir) / experiment_name)
