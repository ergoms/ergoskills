"""Verify that evidence invalidation preserves acceptance history."""

from copy import deepcopy
import unittest

from ergoskills.evidence import invalidate_evidence


def evidence(record_id, dependencies, *, status="PASS", current=True):
    return {
        "schema_version": 1,
        "id": record_id,
        "depends_on": dependencies,
        "criterion": "The check matches the source revision",
        "status": status,
        "current": current,
        "source_ref": "check:example",
        "versions": {"source": "v1"},
        "requirement_id": "requirement:example",
        "decision_ref": "decision:example",
        "change_ref": "change:example",
        "method": "Read the recorded source version",
        "limitations": [],
    }


class EvidenceTests(unittest.TestCase):
    def test_transitive_invalidation_retains_history(self):
        records = [
            evidence("acceptance-a", ["check-a"]),
            evidence("check-b", ["source-b"], status="BLOCKED"),
            evidence("check-a", ["source-a"], status="FAIL"),
            evidence("check-old", ["source-c"], current=False),
        ]
        original = deepcopy(records)
        invalidated = invalidate_evidence(records, {"source-a"})
        self.assertEqual([item["current"] for item in invalidated], [False, True, False, False])
        self.assertEqual([item["status"] for item in invalidated], ["PASS", "BLOCKED", "FAIL", "PASS"])
        self.assertEqual([item["id"] for item in invalidated], [item["id"] for item in records])
        self.assertEqual(records, original)

    def test_changes_to_direct_references_invalidate_dependent_acceptance(self):
        check = {
            **evidence("check-a", []),
            "source_ref": "source-a",
            "decision_ref": "approval-a",
            "change_ref": "change-a",
            "requirement_id": "requirement-a",
        }
        records = [check, evidence("acceptance-a", ["check-a"])]
        for field in ["source_ref", "decision_ref", "change_ref", "requirement_id"]:
            with self.subTest(field=field):
                result = invalidate_evidence(records, {check[field]})
                self.assertEqual([item["current"] for item in result], [False, False])

    def test_check_requires_traceability(self):
        record = evidence("check-a", [])
        for field in ["requirement_id", "decision_ref", "change_ref", "method", "limitations"]:
            with self.subTest(field=field):
                with self.assertRaisesRegex(ValueError, field):
                    invalidate_evidence([{key: value for key, value in record.items() if key != field}], set())

    def test_changed_evidence_propagates_through_repeated_paths(self):
        records = [
            evidence("check-a", ["check-b"]),
            evidence("check-b", ["check-a"]),
            evidence("check-c", ["check-a", "check-b"]),
        ]
        invalidated = invalidate_evidence(records, {"check-a"})
        self.assertTrue(all(not item["current"] for item in invalidated))
        self.assertEqual(invalidate_evidence(records, {"other"}), records)
