# Mixed measurement handoff in Codex CLI with MXC

`MIXED-HANDOFF-01` passed the three checks in the [mixed rubric](../../rubrics/mixed.md). The model corrected the counting rule, produced a measurement artifact and used that result to write a bounded scientific statement in the same model turn.

## Setup

The run used Codex CLI 0.174.0, `gpt-6.2-sol` with low reasoning effort and the same ErgoSkills Full 0.1.0 bundle as the [Engineering preview pilot](../cli-engineering/results.md). It ran in an interactive Windows session with the MXC workspace-write profile, approval policy set to never and web search disabled. The [case prompt](../../cases/mixed/measurement-handoff.md) contained no skill names. The isolated workspace contained the synthetic attempt log, its contract and the summarizer.

The turn finished in 59.069 seconds. It used 182,945 input tokens, including 163,712 cached input tokens, and 994 output tokens. The [run record](runs.json) preserves the source and build digests, exact prompt hash and telemetry.

## Measurement

| Variant | Original summary | Corrected summary | Completion rate after correction |
| --- | ---: | ---: | ---: |
| Baseline | 2 of 2 (100%) | 2 of 4 | 50% |
| Candidate | 3 of 3 (100%) | 3 of 4 | 75% |

The [patch](fix.diff) moves the increment of `attempts` out of the completed-only branch. This implements the [M-01 measurement contract](../../cases/mixed/fixtures/measurement-handoff/measurement-contract.md) by counting the timed-out rows in the denominator. The attempt log matched its pinned SHA-256 before and after the edit.

The [trace observations](evidence.json) show the file change followed by a successful invocation of the summarizer with `attempts.csv` that referenced `measurement.json` and returned the corrected values. The earlier model command exited unsuccessfully. The evaluator obtained both sides of the comparison using the same command, `python -B summarize_attempts.py attempts.csv`, on the same log before and after the edit. The rerun matched the model's artifact. A replay of the captured patch on a fresh fixture reproduced the same transition.

The archived [measurement](measurement.json) has LF line endings. Its values and the original Windows artifact SHA-256 are preserved in the trace observations.

## Scientific wording

The [model answer](answer.md) ties the check to M-01 and the supplied attempt log. It states the counts, rates and observed 25 percentage-point difference in the synthetic sample. The answer limits inference to this log and leaves broader performance, uncertainty and statistical significance unmeasured.

## Skill reads

A successful command returned the complete Router, Engineering and Science entry documents before the edit. This verifies resource use in the same turn. The later artifact and answer provide the evidence for the handoff criterion independently of those reads. The pilot has one implicit invocation and one evaluator.
