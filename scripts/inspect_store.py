"""Argument parser scaffold for inspecting stores."""

from __future__ import annotations

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Inspect a crystallize fact store.")
    parser.add_argument("store_name", help="Store name to inspect.")
    return parser


def main(argv: list[str] | None = None) -> int:
    build_parser().parse_args(argv)
    raise NotImplementedError("Store inspection is scaffolded in this pass.")
