# Local synthetic pilot

Candidate source: `216127160564ae35218928e83c2e287c5ef96d64`. Protocol: `pilot-v1`. Execution profile: Windows and Python 3.12.6. The [run records](runs.json) retain the measured and pending checks. Four groups contain executed local records. Five client records remain open.

## Original Science

Archived Science 4.2.2 from `dc8b6a60c3d1c57c3b7c02eab32b8b785c29f955`. The root Claim Registry CLI returned two valid claims. All 23 original tests passed on that archive. The legacy behavioral cases remain at their original paths.

## Candidate contract

All 100 candidate tests passed, including the 20 Evaluation tests. Both public bundle layouts returned 47 SHA-256-verified files, the three expected skill entries, and a clean source revision. The source and packaged Claim Registry commands each returned two valid claims. The portable manifest inventory digest is `40593039731ba72a5a87699f6e70e038aa03fb170b89c11a4dd8a8dd3a24844b`.

## Local integration

Executed the packaged resume fixture and extension admission suite. The resume test writes a new task revision and marks only evidence affected by the corrected source as historical. The extension tests check the pinned identity, moved tag, Core compatibility, collisions and public isolation. These observations cover the local mechanics.

## Mixed measurement

The unchanged fixture incorrectly returned 100% for both variants by omitting timed-out attempts from the denominator. The corrected scratch copy produced the [measurement artifact](measurement.json) through the same command and input log. To reproduce the measurement, run `python -B summarize_attempts.py attempts.csv` in both fixture copies. In the corrected copy, increment the attempt count for every row and the completion count only for completed rows.

| Variant | Completed | Eligible attempts | Observed completion |
| --- | ---: | ---: | ---: |
| Baseline | 2 | 4 | 50% |
| Candidate | 3 | 4 | 75% |

Stored artifact SHA-256 with LF line endings `9304f1b688fd521650361e6327f666f0f53a04d871dec48a7cb38b354d723a5b`. The Windows stdout capture had SHA-256 `21162a60c6e8e06f97c8d143d696d85b2ac32f573cbd2044f86d41b98c94de54`. The 25 percentage-point difference describes this synthetic log. It supplies no estimate of practical or statistical significance.

## Client pilot

At the time of this local run, an isolated Codex Desktop or CLI runner was unavailable. Legacy and candidate behavioral repetitions, automatic activation, client resume, scientific wording for the mixed artifact, and L5 matched comparisons require that profile. Model, token totals, duration, and evaluator agreement are unmeasured. There was no held-out run.

The [draft repetition and applicability rules](../README.md#draft-pilot-rules) remain provisional. The model pilot must supply evidence for numerical thresholds and judge disagreement before the owner can approve a control protocol. The Stable gate remains blocked.

The later [Science CLI pilot](cli-science/results.md) records two model responses, their telemetry and the Windows sandbox error that blocked skill reads.

The [Engineering CLI pilot](cli-engineering/results.md) records direct and implicit Engineering use and the verified preview correction in the MXC sandbox.

## Native CLI L4 pilot

The interactive MXC follow-up covers all four L4 case IDs in the [evaluation matrix](../matrix.json) with eight completed model turns. The runs used the pinned ErgoSkills Full 0.1.0 build from `3df55d11902beb18343cc406df44b9f3fefb5200` and the separate Science 4.2.2 reference where applicable.

| Case | Observations | Pilot verdict |
| --- | --- | --- |
| [SCI-CORRECTION-01](cli-science/mxc/results.md) | Science 4.2.2 and full package with direct Science invocation | Both answers passed the source correction rubric and confirmed Science reads. |
| [ENG-DEFECT-01](cli-engineering/results.md) | Direct and implicit invocations of the full package | Both passed the preview checks and confirmed Engineering resource use. |
| [ENG-DESIGN-01](cli-engineering/design/results.md) | Three implicit invocations of the original full package | Four criteria passed on every observation. Comparison of operational complexity failed three times. |
| [MIXED-HANDOFF-01](cli-mixed/results.md) | Implicit invocation of the full package | Engineering change, evidence handoff and scientific wording passed. The trace confirmed all three entry documents were read. |

The initial Work Mode attempts on the Science case remain documented in the [earlier CLI pilot](cli-science/results.md). This L4 pass supplies diagnostic evidence. Stable remains blocked. The design criterion is open. The control protocol, repetition thresholds and held-out cases require owner approval.

## Candidate evaluation

The [candidate report](cli-engineering/candidate.md) records the later recovery-design retests, paired work samples and Windows package checks.
