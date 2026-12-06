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
CLI_0174_METRICS = (*CLI_METRICS, "cache_write_input_tokens")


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


def _read_cli_turns(lines: Iterable[str], *, single_boundary: bool) -> tuple[set[str], list[dict]]:
    turns = []
    pending = False
    incomplete = False
    thread_ids = set()
    open_items = set()
    for line in lines:
        if not line.strip():
            continue
        event = json.loads(line)
        if not isinstance(event, dict) or not isinstance(event.get("type"), str):
            raise ValueError("A CLI event must be an object with a type")
        kind = event["type"]
        if single_boundary:
            if not thread_ids and kind != "thread.started":
                raise ValueError("A continuation capture must begin with thread.started")
            if turns or (thread_ids and kind == "thread.started"):
                raise ValueError("A continuation capture requires one thread and one turn")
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
            if single_boundary:
                if not isinstance(usage, dict):
                    raise ValueError("A completed continuation capture requires a usage object")
                for metric in CLI_0174_METRICS:
                    value = usage.get(metric)
                    if value is not None and (type(value) is not int or value < 0):
                        raise ValueError(f"Invalid cumulative CLI telemetry for {metric}")
            turns.append(usage if isinstance(usage, dict) else {})
        elif kind in {"turn.failed", "error"}:
            incomplete = True
        elif single_boundary:
            item = event.get("item")
            if (not pending or kind not in {"item.started", "item.updated", "item.completed"}
                    or not isinstance(item, dict) or not isinstance(item.get("id"), str)
                    or not isinstance(item.get("type"), str)):
                raise ValueError("Unexpected event in a continuation capture")
            if kind == "item.started":
                open_items.add(item["id"])
            elif kind == "item.completed":
                open_items.discard(item["id"])

    if not turns or pending or incomplete or open_items:
        if single_boundary:
            raise ValueError("A continuation capture requires one complete turn")
        turns = []
    return thread_ids, turns


def merge_cli_usage(record: dict, lines: Iterable[str], *, prior_lines: Iterable[str] | None = None) -> dict:
    """Import CLI usage, optionally differencing adjacent cumulative 0.174.0 captures."""
    normalized = normalize_run(record)
    if normalized["profile"]["driver"] != "codex-cli":
        raise ValueError("A CLI trace requires a codex-cli profile")
    if prior_lines is not None and normalized["profile"]["client_version"] != "0.174.0":
        raise ValueError("Continuation accounting requires Codex CLI 0.174.0")
    thread_ids, turns = _read_cli_turns(lines, single_boundary=prior_lines is not None)
    if not turns:
        return normalized
    prior_usage = None
    if prior_lines is not None:
        prior_ids, prior_turns = _read_cli_turns(prior_lines, single_boundary=True)
        if prior_ids != thread_ids:
            raise ValueError("Continuation captures must identify the same thread")
        prior_usage = prior_turns[0]
        for metric in CLI_0174_METRICS:
            before, after = prior_usage.get(metric), turns[0].get(metric)
            if before is not None and after is not None and after < before:
                raise ValueError(f"Cumulative CLI telemetry decreased for {metric}")

    for metric in CLI_METRICS:
        values = [usage.get(metric) for usage in turns]
        if all(type(value) is int and value >= 0 for value in values):
            total = sum(values)
            if prior_usage is not None:
                baseline = prior_usage.get(metric)
                if baseline is None:
                    continue
                total -= baseline
            previous = normalized["telemetry"][metric]
            if previous is not None and previous != total:
                raise ValueError(f"CLI telemetry disagrees with the record for {metric}")
            normalized["telemetry"][metric] = total
    return normalized


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("record", type=Path, help="Local Desktop or CLI run record in JSON")
    parser.add_argument("--cli-jsonl", type=Path, help="Complete local Codex CLI JSONL capture for this run")
    parser.add_argument("--prior-cli-jsonl", type=Path, help="Immediately preceding capture of the same 0.174.0 thread")
    args = parser.parse_args()
    if args.prior_cli_jsonl and not args.cli_jsonl:
        parser.error("--prior-cli-jsonl requires --cli-jsonl")
    try:
        record = json.loads(args.record.read_bytes())
        if args.cli_jsonl is None:
            normalized = normalize_run(record)
        else:
            with args.cli_jsonl.open(encoding="utf-8-sig") as trace:
                if args.prior_cli_jsonl:
                    with args.prior_cli_jsonl.open(encoding="utf-8-sig") as prior:
                        normalized = merge_cli_usage(record, trace, prior_lines=prior)
                else:
                    normalized = merge_cli_usage(record, trace)
    except (OSError, ValueError) as exc:
        print(f"Run registration failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(normalized, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
