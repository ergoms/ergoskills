"""Summarize comparable evaluation runs and list open release evidence."""

import argparse
from collections import Counter
import json
from pathlib import Path
import statistics
import sys

from .record_run import METRICS, VALIDATOR, normalize_run


LEVELS = VALIDATOR.schema["properties"]["level"]["enum"]
STATUS_ORDER = ("FAIL", "BLOCKED", "NOT_RUN", "PASS", "NOT_APPLICABLE")
FIELDS = (
    "protocol_version", "phase", "profile", "configuration", "level", "source", "build",
    "model", "case", "rubric", "context", "skills", "tools",
)


def _has_client_context(run: dict) -> bool:
    return all(value is not None for value in (
        run["profile"]["client_version"], run["model"], run["context"]["sha256"],
    ))


def _identity(run: dict) -> dict:
    identity = {field: run[field] for field in FIELDS}
    identity["criteria"] = sorted((check["id"], check["mandatory"]) for check in run["checks"])
    if (
        run["source"]["dirty"] or run["context"]["sha256"] is None
        or (run["profile"]["driver"] != "local" and (run["build"] is None or not _has_client_context(run)))
    ):
        identity["unverified_context_run"] = run["run_id"]
    return identity


def _open_checks(run: dict) -> list[dict]:
    return [
        {"run_id": run["run_id"], "level": run["level"], "case_id": run["case"]["id"],
         "check_id": check["id"], "status": check["status"], "evidence": check["evidence"],
         "reason": check.get("reason")}
        for check in run["checks"]
        if check["mandatory"] and check["status"] in {"FAIL", "BLOCKED", "NOT_RUN"}
    ]


def _measurements(runs: list[dict], metric: str) -> dict:
    values = [run["telemetry"][metric] for run in runs if run["telemetry"][metric] is not None]
    return {
        "measured": len(values),
        "unavailable": len(runs) - len(values),
        "min": min(values, default=None),
        "max": max(values, default=None),
        "mean": statistics.mean(values) if values else None,
        "sample_stdev": statistics.stdev(values) if len(values) > 1 else None,
    }


def _group(identity: dict, runs: list[dict]) -> dict:
    counts = Counter()
    evidence = set()
    executed = 0
    for run in runs:
        statuses = {check["status"] for check in run["checks"]}
        counts[next(status for status in STATUS_ORDER if status in statuses)] += 1
        executed += bool(statuses & {"PASS", "FAIL"})
        for check in run["checks"]:
            evidence.update(check["evidence"])
    return {
        **identity,
        "repeats": len(runs),
        "executed_repeats": executed,
        "run_ids": [run["run_id"] for run in runs],
        "outcomes": {status: counts[status] for status in STATUS_ORDER},
        "telemetry": {metric: _measurements(runs, metric) for metric in METRICS},
        "evidence": sorted(evidence),
        "unresolved_mandatory": [check for run in runs for check in _open_checks(run)],
    }


def _stable_gate(controls: list[dict]) -> dict:
    candidates = set()
    client_profiles = set()
    covered = set()
    ineligible = []
    for run in controls:
        if (
            run["source"]["dirty"] or run["build"] is None
            or (run["level"] != "L1" and (run["profile"]["driver"] == "local" or not _has_client_context(run)))
        ):
            ineligible.append(run["run_id"])
            continue
        candidates.add((run["protocol_version"], run["source"]["revision"], run["build"]["sha256"]))
        if run["level"] != "L1":
            client_profiles.add(json.dumps([run["profile"], run["model"]], sort_keys=True))
        if any(check["mandatory"] for check in run["checks"]):
            covered.add(run["level"])

    unresolved = [check for run in controls for check in _open_checks(run)]
    mixed_candidates = len(candidates) > 1
    mixed_profiles = len(client_profiles) > 1
    missing = [level for level in LEVELS if level not in covered or mixed_candidates or mixed_profiles]
    return {
        "scope": "recorded mandatory ErgoSkills Full control criteria and level coverage",
        "blocked": True,
        "approval": "pending-approved-control-inventory",
        "recorded_evidence_complete": not (unresolved or missing or ineligible),
        "mixed_candidates": mixed_candidates,
        "mixed_profiles": mixed_profiles,
        "missing_levels": missing,
        "unresolved_mandatory": unresolved,
        "ineligible_control_runs": ineligible,
    }


def summarize_runs(records: list[dict]) -> dict:
    """Report observed outcomes by comparable group and the open control evidence."""
    if not isinstance(records, list):
        raise ValueError("Run summaries require a JSON array or multiple run files")
    runs = sorted((normalize_run(record) for record in records), key=lambda run: run["run_id"])
    if len({run["run_id"] for run in runs}) != len(runs):
        raise ValueError("Each run ID can occur only once")

    groups = {}
    repeats = set()
    controls = []
    for run in runs:
        identity = _identity(run)
        key = json.dumps(identity, sort_keys=True, allow_nan=False)
        repeat = (key, run["repeat"])
        if repeat in repeats:
            raise ValueError(f"Duplicate repeat index for comparable runs: {run['repeat']}")
        repeats.add(repeat)
        groups.setdefault(key, (identity, []))[1].append(run)
        if run["configuration"] == "ergoskills-full" and run["phase"] == "control":
            controls.append(run)

    return {
        "groups": [_group(*group) for _, group in sorted(groups.items())],
        "stable_gate": _stable_gate(controls),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("records", nargs="+", type=Path, help="JSON records or arrays of records")
    args = parser.parse_args()
    records = []
    try:
        for path in args.records:
            item = json.loads(path.read_bytes())
            records.extend(item if isinstance(item, list) else [item])
        summary = summarize_runs(records)
    except (OSError, ValueError) as exc:
        print(f"Run summary failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(summary, indent=2, allow_nan=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
