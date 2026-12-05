"""Validate a run record and optionally import token counts from Codex CLI JSONL."""

import argparse
from copy import deepcopy
import json
from pathlib import Path
import sys
from typing import Iterable

from ergoskills._schemas import error_message, load_validator


VALIDATOR = load_validator("run.schema.json")
METRICS = tuple(VALIDATOR.schema["properties"]["telemetry"]["properties"])
CLI_METRICS = ("input_tokens", "cached_input_tokens", "output_tokens", "reasoning_output_tokens")


def normalize_run(record: dict) -> dict:
    """Return a validated copy with explicit null values for unobserved metrics."""
    error = next(VALIDATOR.iter_errors(record), None)
    if error is not None:
        raise ValueError(f"Invalid evaluation run: {error_message(error)}")
    json.dumps(record, allow_nan=False)
    check_ids = [check["id"] for check in record["checks"]]
    if len(set(check_ids)) != len(check_ids):
        raise ValueError("A run must give every check a unique ID")

    normalized = deepcopy(record)
    recorded_metrics = normalized.get("telemetry", {})
    normalized["telemetry"] = {metric: recorded_metrics.get(metric) for metric in METRICS}
    normalized.setdefault("limitations", [])
    return normalized


def merge_cli_usage(record: dict, lines: Iterable[str]) -> dict:
    """Import totals for metrics observed on every turn in a completed CLI trace."""
    normalized = normalize_run(record)
    if normalized["profile"]["driver"] != "codex-cli":
        raise ValueError("A CLI trace requires a codex-cli profile")
    turns = []
    pending = False
    incomplete = False
    thread_ids = set()
    for line in lines:
        if not line.strip():
            continue
        event = json.loads(line)
        if not isinstance(event, dict) or not isinstance(event.get("type"), str):
            raise ValueError("A CLI event must be an object with a type")
        kind = event["type"]
        if kind == "thread.started":
            thread_id = event.get("thread_id")
            if not isinstance(thread_id, str) or not thread_id.strip():
                raise ValueError("A thread.started event needs a thread ID")
            thread_ids.add(thread_id)
            incomplete = incomplete or pending or len(thread_ids) > 1
        elif kind == "turn.started":
            incomplete = incomplete or pending
            pending = True
        elif kind == "turn.completed":
            incomplete = incomplete or not pending
            pending = False
            usage = event.get("usage")
            turns.append(usage if isinstance(usage, dict) else {})
        elif kind in {"turn.failed", "error"}:
            incomplete = True

    if not turns or pending or incomplete:
        return normalized

    for metric in CLI_METRICS:
        values = [usage.get(metric) for usage in turns]
        if all(type(value) is int and value >= 0 for value in values):
            total = sum(values)
            previous = normalized["telemetry"][metric]
            if previous is not None and previous != total:
                raise ValueError(f"CLI telemetry disagrees with the record for {metric}")
            normalized["telemetry"][metric] = total
    return normalized


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="Local Desktop or CLI run record in JSON")
    parser.add_argument("--cli-jsonl", type=Path, help="Complete local Codex CLI JSONL capture for this run")
    args = parser.parse_args()
    try:
        record = json.loads(args.record.read_bytes())
        if args.cli_jsonl is None:
            normalized = normalize_run(record)
        else:
            with args.cli_jsonl.open(encoding="utf-8-sig") as trace:
                normalized = merge_cli_usage(record, trace)
    except (OSError, ValueError) as exc:
        print(f"Run registration failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(normalized, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
