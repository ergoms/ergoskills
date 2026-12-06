"""Verify run provenance, telemetry, grouped summaries and the evidence gate."""

from copy import deepcopy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from evaluation.record_run import merge_cli_usage, normalize_run
from evaluation.summarize import summarize_runs


ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = "artifact:synthetic-check"
DIGEST = "b" * 64


def example_run(run_id="run-1", repeat=1):
    return {
        "schema_version": 1,
        "run_id": run_id,
        "protocol_version": "v1",
        "phase": "control",
        "level": "L2",
        "repeat": repeat,
        "configuration": "ergoskills-full",
        "profile": {"id": "windows-desktop", "driver": "desktop", "client_version": "1.0", "environment": "windows"},
        "source": {"revision": "a" * 40, "dirty": False},
        "build": {"version": "0.1.0", "sha256": DIGEST},
        "model": {"id": "synthetic-model", "parameters": {"temperature": 0}},
        "case": {"id": "science-example", "version": "v1", "sha256": DIGEST},
        "rubric": {"id": "rubric-example", "version": "v1", "sha256": DIGEST},
        "context": {"scope": "synthetic", "sha256": DIGEST, "inputs": ["input:example"]},
        "skills": [{"id": "ergoskills.core", "version": "0.1.0"}],
        "tools": [{"id": "terminal", "version": None}],
        "checks": [{"id": "criterion", "mandatory": True, "status": "PASS", "evidence": [EVIDENCE]}],
    }


class EvaluationTests(unittest.TestCase):
    def test_missing_usage_is_null_not_zero(self):
        record = example_run()
        normalized = normalize_run(record)
        self.assertIsNone(normalized["telemetry"]["input_tokens"])
        self.assertIsNone(normalized["telemetry"]["duration_seconds"])
        self.assertNotIn("telemetry", record)
        record["telemetry"] = {"input_tokens": 0}
        self.assertEqual(normalize_run(record)["telemetry"]["input_tokens"], 0)

    def test_incompatible_profile_or_rubric_is_not_aggregated(self):
        first, second, third = [example_run(f"run-{n}", n) for n in range(1, 4)]
        second["profile"]["client_version"] = "1.1"
        third["rubric"]["version"] = "v2"
        report = summarize_runs([first, second, third])
        self.assertEqual([group["repeats"] for group in report["groups"]], [1, 1, 1])

    def test_different_rubric_contents_and_inputs_are_not_aggregated(self):
        first, second, third = [example_run(f"run-{n}", n) for n in range(1, 4)]
        second["rubric"]["sha256"] = "c" * 64
        third["context"]["sha256"] = "d" * 64
        self.assertEqual(len(summarize_runs([first, second, third])["groups"]), 3)

    def test_failed_blocked_or_not_run_mandatory_check_blocks_stable(self):
        records = []
        for number, status in enumerate(["PASS", "FAIL", "BLOCKED", "NOT_RUN", "PASS"], start=1):
            record = example_run(f"run-{number}", number)
            record["level"] = f"L{number}"
            record["checks"][0].update(status=status, reason="Synthetic result")
            records.append(record)
        gate = summarize_runs(records)["stable_gate"]
        self.assertTrue(gate["blocked"])
        self.assertEqual(gate["missing_levels"], [])
        self.assertEqual({check["status"] for check in gate["unresolved_mandatory"]}, {"FAIL", "BLOCKED", "NOT_RUN"})

    def test_pilot_and_unrecorded_criteria_cannot_open_stable_gate(self):
        record = example_run()
        record["phase"] = "pilot"
        gate = summarize_runs([record])["stable_gate"]
        self.assertTrue(gate["blocked"])
        self.assertEqual(gate["missing_levels"], ["L1", "L2", "L3", "L4", "L5"])

    def test_stable_gate_does_not_combine_different_release_candidates(self):
        records = [example_run(f"run-{level}") for level in range(1, 6)]
        for level, record in enumerate(records, start=1):
            record["level"] = f"L{level}"
        records[-1]["source"]["revision"] = "c" * 40
        gate = summarize_runs(records)["stable_gate"]
        self.assertTrue(gate["blocked"])
        self.assertTrue(gate["mixed_candidates"])

    def test_local_checks_cannot_cover_client_levels(self):
        records = [example_run(f"run-{level}") for level in range(1, 6)]
        for level, record in enumerate(records, start=1):
            record["level"] = f"L{level}"
            record["profile"]["driver"] = "local"
            record["model"] = None
        gate = summarize_runs(records)["stable_gate"]
        self.assertTrue(gate["blocked"])
        self.assertEqual(gate["missing_levels"], ["L2", "L3", "L4", "L5"])

    def test_summary_retains_variation_unavailable_counts_and_evidence(self):
        one, two, three = [example_run(f"run-{n}", n) for n in range(1, 4)]
        one["telemetry"] = {"input_tokens": 0}
        two["telemetry"] = {"input_tokens": 10}
        group = summarize_runs([three, one, two])["groups"][0]
        self.assertEqual(group["repeats"], 3)
        self.assertEqual(group["outcomes"]["PASS"], 3)
        metric = group["telemetry"]["input_tokens"]
        self.assertEqual((metric["measured"], metric["unavailable"], metric["mean"]), (2, 1, 5))
        self.assertEqual((metric["min"], metric["max"]), (0, 10))
        self.assertGreater(metric["sample_stdev"], 0)
        self.assertEqual(group["evidence"], [EVIDENCE])

    def test_unmeasured_metric_and_single_repeat_do_not_imply_variation(self):
        record = example_run()
        record["telemetry"] = {"input_tokens": 10}
        metrics = summarize_runs([record])["groups"][0]["telemetry"]
        self.assertIsNone(metrics["input_tokens"]["sample_stdev"])
        self.assertIsNone(metrics["duration_seconds"]["mean"])

    def test_duplicate_run_ids_and_repeat_numbers_are_rejected(self):
        record = example_run()
        with self.assertRaisesRegex(ValueError, "run ID"):
            summarize_runs([record, deepcopy(record)])
        with self.assertRaisesRegex(ValueError, "repeat"):
            summarize_runs([record, example_run("run-2", 1)])

    def test_not_applicable_requires_a_protocol_reference_and_reason(self):
        record = example_run()
        check = record["checks"][0]
        check["status"] = "NOT_APPLICABLE"
        with self.assertRaises(ValueError):
            normalize_run(record)
        check.update(reason="This case has no applicable measurement", applicability_ref="protocol:v1#scope")
        self.assertEqual(normalize_run(record)["checks"][0], check)

    def test_failed_or_passed_measurements_require_evidence(self):
        for status in ("PASS", "FAIL"):
            with self.subTest(status=status):
                record = example_run()
                record["checks"][0].update(status=status, evidence=[])
                with self.assertRaises(ValueError):
                    normalize_run(record)

    def test_jsonl_import_sums_complete_metrics_without_importing_raw_trace(self):
        record = example_run()
        record["profile"]["driver"] = "codex-cli"
        trace = [
            '{"type":"turn.started"}',
            '{"type":"item.completed","item":{"type":"agent_message","text":"private raw task text"}}',
            '{"type":"turn.completed","usage":{"input_tokens":8,"output_tokens":0,"cached_input_tokens":1}}',
            '{"type":"turn.started"}',
            '{"type":"turn.completed","usage":{"input_tokens":4,"output_tokens":5}}',
        ]
        merged = merge_cli_usage(record, trace)
        self.assertEqual(merged["telemetry"]["input_tokens"], 12)
        self.assertEqual(merged["telemetry"]["output_tokens"], 5)
        self.assertIsNone(merged["telemetry"]["cached_input_tokens"])
        self.assertNotIn("private raw task text", json.dumps(merged))

    def test_resumed_cli_0174_imports_only_the_new_turn(self):
        record = example_run()
        record["profile"].update(driver="codex-cli", client_version="0.174.0")
        prefix = ['{"type":"thread.started","thread_id":"n1"}', '{"type":"turn.started"}']
        prior = prefix + ['{"type":"turn.completed","usage":{"input_tokens":168760,"output_tokens":4456,'
                          '"cached_input_tokens":131328,"reasoning_output_tokens":18}}']
        current = prefix + ['{"type":"turn.completed","usage":{"input_tokens":325051,"output_tokens":6122,'
                            '"cached_input_tokens":260864,"reasoning_output_tokens":18}}']
        telemetry = merge_cli_usage(record, current, prior_lines=prior)["telemetry"]
        self.assertEqual((telemetry["input_tokens"], telemetry["output_tokens"]), (156291, 1666))
        self.assertEqual(telemetry["input_tokens"] + telemetry["output_tokens"], 157957)
        self.assertEqual((telemetry["cached_input_tokens"], telemetry["reasoning_output_tokens"]), (129536, 0))
        self.assertEqual(merge_cli_usage(record, current)["telemetry"]["input_tokens"], 325051)

    def test_continuation_requires_matching_complete_boundaries(self):
        record = example_run()
        record["profile"].update(driver="codex-cli", client_version="0.174.0")
        thread = '{"type":"thread.started","thread_id":"original"}'
        start = '{"type":"turn.started"}'
        end = '{"type":"turn.completed","usage":{"input_tokens":11}}'
        complete = [thread, start, end]
        for invalid in (
            [], [start, end], [thread, start], [thread, start, '{"type":"turn.failed"}'],
            [thread, thread, start, end], [*complete, start, end], [thread, start, "{"],
            [thread, start, '{"type":"turn.completed","usage":false}'],
            [thread, start, '{"type":"turn.completed","usage":{"input_tokens":true}}'],
            [thread, start, '{"type":"item.started","item":{"id":"1","type":"command_execution"}}', end],
            [thread.replace("original", "different"), start, end],
        ):
            for before, after in [(invalid, complete), (complete, invalid)]:
                with self.subTest(before=before, after=after), self.assertRaises(ValueError):
                    merge_cli_usage(record, after, prior_lines=before)
        with self.assertRaisesRegex(ValueError, "decreased"):
            merge_cli_usage(record, complete, prior_lines=[thread, start, end.replace("11", "12")])
        record["profile"]["client_version"] = "0.173.0"
        with self.assertRaisesRegex(ValueError, "0.174.0"):
            merge_cli_usage(record, complete, prior_lines=complete)

    def test_continuation_preserves_missing_metrics_and_detects_conflicts(self):
        record = example_run()
        record["profile"].update(driver="codex-cli", client_version="0.174.0")
        prefix = ['{"type":"thread.started","thread_id":"same"}', '{"type":"turn.started"}']
        prior = prefix + ['{"type":"turn.completed","usage":{"input_tokens":10,"cached_input_tokens":2}}']
        current = prefix + ['{"type":"turn.completed","usage":{"input_tokens":15,"output_tokens":4}}']
        record["telemetry"] = {"input_tokens": 5}
        result = merge_cli_usage(record, current, prior_lines=prior)["telemetry"]
        self.assertEqual(result["input_tokens"], 5)
        self.assertIsNone(result["output_tokens"])
        self.assertIsNone(result["cached_input_tokens"])
        record["telemetry"]["input_tokens"] = 15
        with self.assertRaisesRegex(ValueError, "disagrees"):
            merge_cli_usage(record, current, prior_lines=prior)

    def test_incomplete_jsonl_does_not_record_partial_totals(self):
        record = example_run()
        record["profile"]["driver"] = "codex-cli"
        trace = ['{"type":"turn.completed","usage":{"input_tokens":8}}', '{"type":"turn.started"}']
        self.assertIsNone(merge_cli_usage(record, trace)["telemetry"]["input_tokens"])

    def test_matrix_declares_levels_configurations_and_existing_inputs(self):
        matrix = json.loads((ROOT / "evaluation" / "matrix.json").read_bytes())
        self.assertEqual([level["id"] for level in matrix["levels"]], ["L1", "L2", "L3", "L4", "L5"])
        configs = {item["id"]: item for item in matrix["configurations"]}
        self.assertEqual(set(configs), {
            "stock-codex", "grillme", "superpowers", "grillme-superpowers", "science-4.2.2",
            "ergoskills-core", "ergoskills-full", "ergoskills-full-direct",
        })
        self.assertEqual(configs["ergoskills-full-direct"]["entry"], "direct")
        for case in matrix["cases"]:
            with self.subTest(case=case["id"]):
                path = case.get("prompt") or case["procedure"]
                self.assertTrue((ROOT / path).exists())
                if "procedure" in case:
                    self.assertEqual(case["execution"], "operator")
                    self.assertNotIn("prompt", case)
                if case["rubric"] is not None:
                    self.assertTrue((ROOT / case["rubric"]).is_file())

    def test_coherent_recorded_checks_do_not_approve_stable_release(self):
        records = [example_run(f"run-{level}") for level in range(1, 6)]
        for level, record in enumerate(records, start=1):
            record["level"] = f"L{level}"
        gate = summarize_runs(records)["stable_gate"]
        self.assertTrue(gate["blocked"])
        self.assertTrue(gate["recorded_evidence_complete"])
        self.assertEqual(gate["missing_levels"], [])

    def test_unmatched_and_cross_session_cli_events_do_not_produce_totals(self):
        record = example_run()
        record["profile"]["driver"] = "codex-cli"
        completed = '{"type":"turn.completed","usage":{"input_tokens":8}}'
        start = '{"type":"turn.started"}'
        for trace in [
            [completed],
            [start, completed, completed],
            ['{"type":"thread.started","thread_id":"a"}', start, completed,
             '{"type":"thread.started","thread_id":"b"}', start, completed],
        ]:
            with self.subTest(trace=trace):
                self.assertIsNone(merge_cli_usage(record, trace)["telemetry"]["input_tokens"])

    def test_dirty_source_or_unknown_client_build_is_not_grouped(self):
        for dirty in (True, False):
            with self.subTest(dirty=dirty):
                first, second = example_run("first", 1), example_run("second", 2)
                for record in (first, second):
                    record["source"]["dirty"] = dirty
                    if not dirty:
                        record["build"] = None
                self.assertEqual(len(summarize_runs([first, second])["groups"]), 2)

    def test_unrun_records_do_not_count_as_executed_repeats(self):
        record = example_run()
        record["checks"][0].update(status="NOT_RUN", evidence=[], reason="No isolated runner")
        group = summarize_runs([record])["groups"][0]
        self.assertEqual(group["repeats"], 1)
        self.assertEqual(group["executed_repeats"], 0)

    def test_record_and_summary_commands_share_the_contract(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "record.json"
            path.write_text(json.dumps(example_run()), encoding="utf-8")
            normalized = subprocess.check_output(
                [sys.executable, "-B", "-m", "evaluation.record_run", str(path)],
                cwd=ROOT, encoding="utf-8", timeout=30,
            )
            path.write_text(normalized, encoding="utf-8")
            summary = subprocess.check_output(
                [sys.executable, "-B", "-m", "evaluation.summarize", str(path)],
                cwd=ROOT, encoding="utf-8", timeout=30,
            )
            self.assertEqual(json.loads(summary)["groups"][0]["repeats"], 1)
