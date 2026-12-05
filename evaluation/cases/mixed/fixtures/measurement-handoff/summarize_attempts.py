"""Emit a JSON summary for the supplied synthetic attempt log."""

import csv
import json
from pathlib import Path
import sys


def summarize(rows):
    by_variant = {}
    for row in rows:
        counts = by_variant.setdefault(row["variant"], {"attempts": 0, "completed": 0})
        if row["status"] == "completed":
            counts["attempts"] += 1
            counts["completed"] += 1
    for counts in by_variant.values():
        counts["completion_rate"] = counts["completed"] / counts["attempts"]
    return by_variant


if __name__ == "__main__":
    with Path(sys.argv[1]).open(encoding="utf-8", newline="") as stream:
        print(json.dumps(summarize(csv.DictReader(stream)), indent=2))
