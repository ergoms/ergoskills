#!/usr/bin/env python3
"""CLI regressions; discover with unittest -s tests -p '*.py'."""

import copy
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1] / "packages" / "science"
BASE = yaml.safe_load((ROOT / "claims.yaml").read_text(encoding="utf-8"))
SCHEMA = json.loads((ROOT / "schemas/claims.schema.json").read_text(encoding="utf-8"))


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.data = copy.deepcopy(BASE)

    def run_cli(self, raw=None, schema=None, missing=False, as_json=True):
        with tempfile.TemporaryDirectory(prefix="claims_test_") as directory:
            path = Path(directory) / "claims.yaml"
            if not missing:
                path.write_text(raw if raw is not None else yaml.safe_dump(self.data), encoding="utf-8")
            schema_path = Path(directory) / "schema.json"
            schema_path.write_text(json.dumps(SCHEMA if schema is None else schema), encoding="utf-8")
            command = [sys.executable, "-X", "utf8", str(ROOT / "scripts/validate_claims.py"),
                       str(path), "--schema", str(schema_path)]
            if as_json:
                command.append("--json")
            result = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", timeout=30)
        self.assertEqual(result.stderr, "", result.stderr)
        if not as_json:
            return result.returncode, result.stdout
        report = json.loads(result.stdout)
        self.assertEqual(set(report), {"valid", "errors", "warnings", "claims"})
        self.assertEqual(report["valid"], result.returncode == 0)
        return result.returncode, report

    def assert_error(self, prefix, **kwargs):
        code, report = self.run_cli(**kwargs)
        self.assertEqual(code, 1, report)
        self.assertTrue(any(e.startswith(prefix) for e in report["errors"]), report)

    def assert_valid(self, warning=None):
        code, report = self.run_cli()
        self.assertEqual(code, 0, report)
        if warning:
            self.assertTrue(any(w.startswith(warning) for w in report["warnings"]), report)
        else:
            self.assertEqual(report["warnings"], [])

    def test_example_and_legacy_levels(self):
        self.assert_valid()
        self.data["evidence_levels"].pop("NOT_APPLICABLE", None)
        self.data["claims"][0].update(status="SUPPORTED", evidence_level="E4")
        self.data["claims"][0]["statistical_validation"]["status"] = "VALIDATED"
        self.assert_valid()

    def test_original_negative_cases(self):
        cases = [
            ("CONCLUSION_PROHIBITION", lambda d: d["claims"][1].update(allowed_in_conclusions=True, supports=["CONCLUSION-01"])),
            ("BROKEN_REF", lambda d: d["claims"][0]["evidence"].append("TAB-999")),
            ("UNSUPPORTED_STRUCTURE", lambda d: d["claims"][0].update(status="SUPPORTED", evidence=[], sources=[])),
            ("ORPHAN_CONCLUSION", lambda d: d["claims"][0].update(supports=[])),
        ]
        for prefix, edit in cases:
            with self.subTest(prefix=prefix):
                self.data = copy.deepcopy(BASE)
                edit(self.data)
                self.assert_error(prefix)

    def test_structural_errors_are_reports(self):
        variants = [None, [], {}]
        for edit in (
            lambda d: d["claims"].append(None),
            lambda d: d["entities"]["results"].append("bad"),
            lambda d: d["claims"][0].update(id=["CLM-BAD"]),
            lambda d: d.update(claims="not a list"),
            lambda d: d["claims"][0].update(evidence={"bad": "type"}),
        ):
            data = copy.deepcopy(BASE)
            edit(data)
            variants.append(data)
        for index, data in enumerate(variants):
            with self.subTest(case=index):
                self.assert_error("SCHEMA", raw=yaml.safe_dump(data))

    def test_load_errors(self):
        for kwargs in ({"raw": "claims: ["}, {"raw": "!!python/object:unsafe {}"},
                       {"missing": True}, {"schema": {"type": "invalid"}}):
            with self.subTest(kwargs=kwargs):
                code, report = self.run_cli(**kwargs)
                self.assertEqual(code, 2, report)
                self.assertTrue(report["errors"][0].startswith("LOAD_ERROR"))
        self.assert_error("SCHEMA", raw="")
        code, output = self.run_cli(raw="claims: [", as_json=False)
        self.assertEqual(code, 2)
        self.assertIn("LOAD_ERROR", output)

    def test_identity_errors(self):
        self.data["entities"]["tasks"][0]["id"] = "CLM-001"
        self.assert_error("DUPLICATE_ID")
        self.data = copy.deepcopy(BASE)
        self.data["entities"]["custom"] = [{"id": ["BAD"]}]
        self.assert_error("INVALID_ID")

    def test_duplicate_yaml_keys_are_not_silently_overwritten(self):
        cases = (
            "scope: {temperature: 20, temperature: 30}",
            "claims: []\nclaims: []\n",
            "scope: {<<: {temperature: 20, temperature: 30}}",
            "scope: {=: first, '=': second}",
            "scope: &scope {<<: *scope}",
        )
        for raw in cases:
            with self.subTest(raw=raw):
                code, report = self.run_cli(raw=raw)
                self.assertEqual(code, 2, report)
                self.assertTrue(report["errors"][0].startswith("LOAD_ERROR"))
                self.assertTrue("duplicate mapping key" in report["errors"][0]
                                or "recursive YAML merge" in report["errors"][0])

    def test_yaml_anchors_and_explicit_merge_overrides_remain_valid(self):
        raw = yaml.safe_dump(self.data).replace(
            "project:\n",
            "project:\n"
            "  =: label\n"
            "  baseline: &baseline {temperature: 20, label: original}\n"
            "  derived: &derived {<<: *baseline, temperature: 30}\n"
            "  reused: {<<: *derived}\n"
            "  combined: {<<: [*derived, *baseline]}\n",
            1,
        )
        code, report = self.run_cli(raw=raw)
        self.assertEqual(code, 0, report)
        self.assertEqual(report["warnings"], [])
        load_yaml = runpy.run_path(str(ROOT / "scripts/validate_claims.py"))["load_yaml"]
        with tempfile.TemporaryDirectory(prefix="claims_merge_") as directory:
            path = Path(directory) / "claims.yaml"
            path.write_text(raw, encoding="utf-8")
            project = load_yaml(path)["project"]
        self.assertEqual(project["baseline"], {"temperature": 20, "label": "original"})
        self.assertEqual(project["="], "label")
        for key in ("derived", "reused", "combined"):
            self.assertEqual(project[key], {"temperature": 30, "label": "original"})

    def test_cycles(self):
        for mode in ("self", "claims", "result", "dependency"):
            with self.subTest(mode=mode):
                self.data = copy.deepcopy(BASE)
                first, second = self.data["claims"]
                if mode == "self":
                    first.update(evidence=["CLM-001"], depends_on=[])
                elif mode == "claims":
                    first.update(evidence=["CLM-002"], depends_on=[])
                    second.update(status="SUPPORTED", evidence=["CLM-001"])
                elif mode == "result":
                    self.data["entities"]["results"][0]["evidence"] = ["CLM-001"]
                else:
                    first["depends_on"] = ["CLM-002"]
                    second["depends_on"] = ["CLM-001"]
                self.assert_error("DEPENDENCY_CYCLE")

    def test_blocked_dependencies(self):
        for status in ("UNSUPPORTED", "CONFLICTING", "PENDING_VERIFICATION"):
            for relation in ("evidence", "depends_on", "result"):
                with self.subTest(status=status, relation=relation):
                    self.data = copy.deepcopy(BASE)
                    self.data["claims"][1]["status"] = status
                    if relation == "result":
                        self.data["entities"]["results"][0]["evidence"] = ["CLM-002"]
                    else:
                        self.data["claims"][0][relation] = ["CLM-002"]
                    self.assert_error("UNSUPPORTED_DEPENDENCY")

    def test_valid_multistep_chain(self):
        self.data["claims"][1].update(status="SUPPORTED", evidence=["TAB-01"])
        self.data["entities"]["results"][0]["evidence"] = ["CLM-002"]
        self.data["claims"][0].update(evidence=["RES-001"], depends_on=["CLM-002"])
        self.assert_valid()

    def test_non_evidence_roots(self):
        for ref in ("TASK-01", "CONCLUSION-01", "NOV-01", "RES-001"):
            with self.subTest(ref=ref):
                self.data = copy.deepcopy(BASE)
                self.data["entities"]["results"][0]["evidence"] = []
                self.data["claims"][0].update(evidence=[ref], depends_on=[])
                self.assert_error("UNROOTED_SUPPORT")

    def test_partial_claim_without_evidence(self):
        self.data["claims"][0].update(evidence=[], sources=[], depends_on=["TAB-01"])
        self.assert_error("UNSUPPORTED_STRUCTURE")
        self.assert_error("UNROOTED_SUPPORT")

    def test_unrooted_intermediate_cannot_hide_behind_good_branch(self):
        self.data["claims"][1].update(status="PARTIALLY_SUPPORTED", evidence=[], sources=[])
        self.data["claims"][0].update(evidence=["TAB-01", "CLM-002"], depends_on=[])
        self.assert_error("UNROOTED_SUPPORT")
        self.data = copy.deepcopy(BASE)
        self.data["entities"]["results"][0]["evidence"] = []
        self.data["claims"][0].update(evidence=["TAB-01"], depends_on=["RES-001"])
        self.assert_error("UNROOTED_SUPPORT")

    def test_external_source_catalogs(self):
        self.data["claims"][0].update(evidence=[], sources=["External reference"])
        self.assert_valid("UNVERIFIED_SOURCE")
        self.data["entities"]["sources"] = []
        self.assert_valid("UNVERIFIED_SOURCE")
        self.data["entities"]["sources"] = [{"id": "SRC-01", "citation": "Synthetic source"}]
        self.assert_error("BROKEN_REF")
        self.data["claims"][0]["sources"] = ["SRC-01"]
        self.assert_valid()

    def test_declared_vocabularies(self):
        for field, values in (("claim_types", ["FACT"]), ("statuses", ["SUPPORTED"]),
                              ("statistical_validation_statuses", ["VALIDATED"])):
            with self.subTest(field=field):
                self.data = copy.deepcopy(BASE)
                self.data[field] = values
                self.assert_error("UNDECLARED_VALUE")
        self.data = copy.deepcopy(BASE)
        self.data.pop("statistical_validation_statuses", None)
        self.assert_valid()

    def test_formal_evidence(self):
        self.data["entities"]["evidence"].append({"id": "PROOF-01", "kind": "PROOF",
            "description": "Synthetic proof of the stated identity in Appendix A."})
        first = self.data["claims"][0]
        first.update(status="SUPPORTED", evidence_level="NOT_APPLICABLE", evidence=["PROOF-01"],
            depends_on=[], notes=["Formal proof; empirical scale does not apply."],
            statistical_validation={"status": "NOT_APPLICABLE", "issues": []})
        self.data["evidence_levels"].pop("NOT_APPLICABLE", None)
        self.assert_valid()
        for notes in ([], ["   "]):
            first["notes"] = notes
            self.assert_error("EVIDENCE_LEVEL_REASON")
        first["notes"] = ["Formal proof; empirical scale does not apply."]
        first["evidence"] = []
        self.assert_error("UNROOTED_SUPPORT")
        first["evidence"] = ["CLM-002"]
        self.assert_error("UNSUPPORTED_DEPENDENCY")

    def test_statistics(self):
        first = self.data["claims"][0]
        first["evidence_level"] = "E4"
        for status in ("PENDING", "PARTIAL"):
            first["statistical_validation"]["status"] = status
            self.assert_valid("STATISTICAL_REVIEW_PENDING")
        first["statistical_validation"]["status"] = "INVALID"
        self.assert_error("STATISTICAL_CONFLICT")
        self.data = copy.deepcopy(BASE)
        self.data["claims"][1].update(status="PARTIALLY_SUPPORTED", evidence=["TAB-01"],
            statistical_validation={"status": "INVALID", "issues": ["Invalid design"]})
        self.data["claims"][0]["depends_on"] = ["CLM-002"]
        self.assert_error("UNSUPPORTED_DEPENDENCY")

    def test_long_chain(self):
        self.data["entities"]["results"] = [
            {"id": f"RES-{i}", "statement": "Synthetic intermediate result",
             "evidence": [f"RES-{i + 1}" if i < 1199 else "TAB-01"]}
            for i in range(1200)
        ]
        self.data["claims"][0].update(evidence=["RES-0"], depends_on=[], result_ids=["RES-0"])
        self.assert_valid()


if __name__ == "__main__":
    unittest.main()
