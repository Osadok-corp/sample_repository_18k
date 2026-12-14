"""Command-line entry point for inspecting a JSON pipeline description."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from .config import load_config
from .formatting import render_summary
from .engine import Pipeline
from .models import Task


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="atlasflow")
    parser.add_argument("config", type=Path)
    parser.add_argument("--pretty", action="store_true")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    with args.config.open("r", encoding="utf-8") as stream:
        specification = json.load(stream)
    pipeline = Pipeline()
    for item in specification.get("tasks", []):
        # CLI tasks are deliberately limited to constant-value tasks.
        value = item.get("value")
        pipeline.add(Task(item["name"], lambda value=value: value,
                          dependencies=item.get("dependencies", []),
                          retries=item.get("retries", 0)))
    result = pipeline.run()
    print(render_summary(result) if args.pretty else json.dumps(
        {"run_id": result.run_id, "succeeded": result.succeeded}))
    return 0 if result.succeeded else 1


if __name__ == "__main__":
    raise SystemExit(main())
