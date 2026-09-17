#!/usr/bin/env python3
from pathlib import Path
import copy
import json
import subprocess
import tempfile
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = yaml.safe_load((ROOT / "claims.yaml").read_text(encoding="utf-8"))


def run(data):
    with tempfile.NamedTemporaryFile("w", suffix=".yaml", delete=False, encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False)
        path = f.name
    result = subprocess.run(
        [
            "python",
            str(ROOT / "scripts" / "validate_claims.py"),
            path,
            "--schema",
            str(ROOT / "schemas" / "claims.schema.json"),
            "--json",
        ],
        capture_output=True,
        text=True,
    )
    return result.returncode, json.loads(result.stdout)


code, report = run(copy.deepcopy(BASE))
assert code == 0 and report["valid"]

cases = []

d = copy.deepcopy(BASE)
d["claims"][1]["allowed_in_conclusions"] = True
d["claims"][1]["supports"] = ["CONCLUSION-01"]
cases.append(d)

d = copy.deepcopy(BASE)
d["claims"][0]["evidence"].append("TAB-999")
cases.append(d)

d = copy.deepcopy(BASE)
d["claims"][0]["evidence"] = []
d["claims"][0]["sources"] = []
cases.append(d)

d = copy.deepcopy(BASE)
d["claims"][0]["supports"] = []
cases.append(d)

for case in cases:
    code, report = run(case)
    assert code == 1 and not report["valid"] and report["errors"]

print("All claims validator smoke tests passed.")
