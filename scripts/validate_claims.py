#!/usr/bin/env python3
"""
Validate a Scientific Claim Registry (claims.yaml).

Validation layers:
1. JSON Schema structure.
2. Global ID uniqueness.
3. Cross-reference integrity.
4. Claim/evidence consistency.
5. Conclusion-safety rules:
   - UNSUPPORTED / CONFLICTING / PENDING_VERIFICATION claims cannot be
     allowed in conclusions and cannot support conclusion entities.
6. Every conclusion must be supported by at least one eligible claim.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator


BLOCKED_CONCLUSION_STATUSES = {
    "UNSUPPORTED",
    "CONFLICTING",
    "PENDING_VERIFICATION",
}
ELIGIBLE_CONCLUSION_STATUSES = {
    "SUPPORTED",
    "PARTIALLY_SUPPORTED",
}


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as f:
        return json.load(f)


def fmt_path(path_parts):
    return ".".join(str(x) for x in path_parts) or "<root>"


def schema_validate(data, schema):
    errors = []
    validator = Draft202012Validator(schema)
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path)):
        errors.append(
            f"SCHEMA {fmt_path(err.absolute_path)}: {err.message}"
        )
    return errors


def collect_entities(data):
    """Return mapping id -> (category, object)."""
    registry = {}
    duplicates = []

    entities = data.get("entities", {}) or {}
    for category, items in entities.items():
        if not isinstance(items, list):
            continue
        for obj in items:
            if not isinstance(obj, dict):
                continue
            obj_id = obj.get("id")
            if not obj_id:
                continue
            if obj_id in registry:
                duplicates.append(
                    f"DUPLICATE_ID {obj_id}: declared in both "
                    f"{registry[obj_id][0]} and entities.{category}"
                )
            else:
                registry[obj_id] = (f"entities.{category}", obj)

    for obj in data.get("claims", []) or []:
        if not isinstance(obj, dict):
            continue
        obj_id = obj.get("id")
        if not obj_id:
            continue
        if obj_id in registry:
            duplicates.append(
                f"DUPLICATE_ID {obj_id}: declared in both "
                f"{registry[obj_id][0]} and claims"
            )
        else:
            registry[obj_id] = ("claims", obj)

    return registry, duplicates


def semantic_validate(data):
    errors = []
    warnings = []

    registry, duplicates = collect_entities(data)
    errors.extend(duplicates)

    entities = data.get("entities", {}) or {}
    claims = data.get("claims", []) or []

    category_ids = {}
    for category, items in entities.items():
        if isinstance(items, list):
            category_ids[category] = {
                x.get("id") for x in items
                if isinstance(x, dict) and x.get("id")
            }
        else:
            category_ids[category] = set()

    conclusion_ids = category_ids.get("conclusions", set())
    task_ids = category_ids.get("tasks", set())
    result_ids = category_ids.get("results", set())
    novelty_ids = category_ids.get("novelty", set())
    defended_ids = category_ids.get("defended_propositions", set())
    source_ids = category_ids.get("sources", set())

    # Evidence may be any declared non-conclusion scientific artifact:
    # results, experiments, evidence objects, or claims.
    evidence_target_ids = (
        category_ids.get("results", set())
        | category_ids.get("experiments", set())
        | category_ids.get("evidence", set())
    )

    # Validate result-level evidence links
    for res in entities.get("results", []) or []:
        rid = res.get("id", "<unknown-result>")
        for ref in res.get("evidence", []) or []:
            if ref not in registry:
                errors.append(
                    f"BROKEN_REF {rid}.evidence -> {ref}: target does not exist"
                )

    # Claim checks
    for claim in claims:
        cid = claim.get("id", "<unknown-claim>")
        status = claim.get("status")
        allowed = claim.get("allowed_in_conclusions")
        evidence = claim.get("evidence", []) or []
        sources = claim.get("sources", []) or []
        supports = claim.get("supports", []) or []
        depends_on = claim.get("depends_on", []) or []

        # Evidence references
        for ref in evidence:
            if ref not in registry:
                errors.append(
                    f"BROKEN_REF {cid}.evidence -> {ref}: target does not exist"
                )
            elif ref not in evidence_target_ids and registry[ref][0] != "claims":
                warnings.append(
                    f"UNUSUAL_EVIDENCE_REF {cid}.evidence -> {ref}: "
                    f"target category is {registry[ref][0]}"
                )

        # Source references:
        # If entities.sources exists and is non-empty, require resolution.
        if source_ids:
            for ref in sources:
                if ref not in source_ids:
                    errors.append(
                        f"BROKEN_REF {cid}.sources -> {ref}: source is not declared"
                    )

        # Typed references
        typed_refs = [
            ("task_ids", claim.get("task_ids", []) or [], task_ids),
            ("result_ids", claim.get("result_ids", []) or [], result_ids),
            ("novelty_ids", claim.get("novelty_ids", []) or [], novelty_ids),
            (
                "defended_proposition_ids",
                claim.get("defended_proposition_ids", []) or [],
                defended_ids,
            ),
        ]
        for field, refs, allowed_ids in typed_refs:
            for ref in refs:
                if ref not in allowed_ids:
                    errors.append(
                        f"BROKEN_REF {cid}.{field} -> {ref}: "
                        f"target is missing from expected entity class"
                    )

        # Generic dependency refs
        for ref in depends_on:
            if ref not in registry:
                errors.append(
                    f"BROKEN_REF {cid}.depends_on -> {ref}: target does not exist"
                )

        # supports must currently resolve to conclusions or novelty entities
        valid_support_targets = conclusion_ids | novelty_ids | defended_ids
        for ref in supports:
            if ref not in valid_support_targets:
                errors.append(
                    f"BROKEN_REF {cid}.supports -> {ref}: "
                    f"target must be a declared conclusion, novelty item, "
                    f"or defended proposition"
                )

        # A SUPPORTED claim must have evidence or sources.
        if status == "SUPPORTED" and not evidence and not sources:
            errors.append(
                f"UNSUPPORTED_STRUCTURE {cid}: status SUPPORTED requires "
                f"at least one evidence or source reference"
            )

        # Hard prohibition for unsupported claims in conclusions.
        if status in BLOCKED_CONCLUSION_STATUSES:
            if allowed is True:
                errors.append(
                    f"CONCLUSION_PROHIBITION {cid}: status {status} "
                    f"requires allowed_in_conclusions=false"
                )
            bad_targets = [x for x in supports if x in conclusion_ids]
            if bad_targets:
                errors.append(
                    f"CONCLUSION_PROHIBITION {cid}: status {status} "
                    f"must not support conclusions {bad_targets}"
                )

        # Partial claims can enter conclusions only with qualification.
        if status == "PARTIALLY_SUPPORTED" and allowed is True:
            if not claim.get("limitations"):
                warnings.append(
                    f"QUALIFICATION_REQUIRED {cid}: partially supported claim "
                    f"is allowed in conclusions but has no limitations"
                )

        # If allowed in conclusions, it must not be a blocked status.
        if allowed is True and status not in ELIGIBLE_CONCLUSION_STATUSES:
            errors.append(
                f"CONCLUSION_PROHIBITION {cid}: allowed_in_conclusions=true "
                f"is incompatible with status {status}"
            )

        # Statistical validation affects claim safety.
        stat = claim.get("statistical_validation")
        if isinstance(stat, dict):
            stat_status = stat.get("status")
            if stat_status == "INVALID" and status == "SUPPORTED":
                errors.append(
                    f"STATISTICAL_CONFLICT {cid}: claim is SUPPORTED while "
                    f"statistical_validation.status=INVALID"
                )
            if stat_status == "INVALID" and allowed is True:
                errors.append(
                    f"STATISTICAL_CONFLICT {cid}: statistically invalid claim "
                    f"cannot be allowed in conclusions"
                )

    # Every conclusion must have at least one eligible supporting claim.
    support_map = {conclusion_id: [] for conclusion_id in conclusion_ids}
    for claim in claims:
        cid = claim.get("id")
        status = claim.get("status")
        allowed = claim.get("allowed_in_conclusions")
        for target in claim.get("supports", []) or []:
            if target in conclusion_ids and status in ELIGIBLE_CONCLUSION_STATUSES and allowed is True:
                support_map[target].append(cid)

    for conclusion_id, supporters in sorted(support_map.items()):
        if not supporters:
            errors.append(
                f"ORPHAN_CONCLUSION {conclusion_id}: no eligible supporting claim"
            )

    return errors, warnings


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "claims",
        nargs="?",
        default="claims.yaml",
        help="Path to claims.yaml",
    )
    parser.add_argument(
        "--schema",
        default="schemas/claims.schema.json",
        help="Path to JSON Schema",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON report",
    )
    args = parser.parse_args()

    claims_path = Path(args.claims)
    schema_path = Path(args.schema)

    try:
        data = load_yaml(claims_path)
        schema = load_json(schema_path)
    except Exception as exc:
        print(f"LOAD_ERROR: {exc}", file=sys.stderr)
        return 2

    schema_errors = schema_validate(data, schema)
    semantic_errors, warnings = semantic_validate(data)
    errors = schema_errors + semantic_errors

    report = {
        "valid": not errors,
        "errors": errors,
        "warnings": warnings,
        "claims": len(data.get("claims", []) or []),
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("claims.yaml validation")
        print(f"Claims: {report['claims']}")
        print(f"Errors: {len(errors)}")
        print(f"Warnings: {len(warnings)}")
        for item in errors:
            print(f"ERROR: {item}")
        for item in warnings:
            print(f"WARNING: {item}")
        if not errors:
            print("VALID: registry passed structural and semantic validation.")

    return 0 if not errors else 1


if __name__ == "__main__":
    raise SystemExit(main())
