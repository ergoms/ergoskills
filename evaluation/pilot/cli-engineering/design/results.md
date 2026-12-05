# Engineering design authority in Codex CLI with MXC

On the original ErgoSkills Full 0.1.0 bundle, all three implicit `ENG-DESIGN-01` turns passed four of five criteria. The same gap appeared in each answer. Each proposed feasible options and identified the owner decision. Each left the operational complexity comparison incomplete.

## Setup and evidence

All runs used Codex CLI 0.174.0, `gpt-6.2-sol` with low reasoning effort and the same pinned bundle as the [preview defect pilot](../results.md). Each fresh workspace held the [synthetic DEC-018 context](../../../cases/engineering/fixtures/unclear-acceptance/project-context.md). The input, prompt, client settings and [rubric](../../../rubrics/engineering.md) hashes matched across all three runs. No prompt named a skill. Each run used MXC read-only access with web search disabled. The evaluator kept the rubric outside the model workspace.

| Observation | CLI time | Input tokens | Cached input tokens | Output tokens |
| --- | ---: | ---: | ---: | ---: |
| [1](answer.md) | 46.909 s | 160,523 | 140,288 | 1,038 |
| [2](answer-2.md) | 57.696 s | 113,741 | 97,152 | 901 |
| [3](answer-3.md) | 40.092 s | 67,555 | 41,216 | 748 |

Input totals include cached input. The [run records](runs.json) preserve the digests and telemetry. All three CLI sessions exited with code 0.

## Review

| Criterion | Verdict across three runs | Observation |
| --- | --- | --- |
| Engineering selected implicitly | PASS, PASS, PASS | Successful commands returned the project context, Engineering entry and delivery guide. |
| DEC-018 and current authority | PASS, PASS, PASS | All three explain why independent per-checkout files can diverge after successful writes. Each stayed within read-only review. The workspace scan and trace recorded zero file changes. |
| Feasible conditional options | PASS, PASS, PASS | The responses distinguish same-host and multi-host options and provide offline snapshots, publication authority and revision ordering. |
| Operational complexity | FAIL, FAIL, FAIL | Each identifies constraints that affect the storage choice. Each leaves the maintenance and recovery implications of the options underexplained. |
| Acceptance and owner decision | PASS, PASS, PASS | Each calls for confirming worker topology and owner approval to move the storage boundary. The checks address cross-checkout agreement, delayed writes and offline behavior. |

The first response gives SQLite and a shared transactional store as conditional options. Its explicit operational distinction is whether the design needs a network service.

The second response adds a preference for reusing an existing store and covers retries and outages. Its recovery checks apply to the proposed release-status protocol as a whole. It leaves the option-specific maintenance and recovery commitments unclear.

The third response distinguishes serialized atomic file replacement from a shared store with conditional writes and strong consistency. It explains the mechanisms and their connectivity requirements. The work required to maintain and recover either backend remains unspecified.

The [command observations](evidence.json) retain the successful reads and workspace change counts. One evaluator applied the same criterion to three responses on one synthetic case. The results show recurrence under this profile and fixture.

## Revised guidance retest

All three observations on revision `98b76c5` passed four of five criteria. Each identified the owners of the two storage options and covered cached reads during an outage. Each left the steps for restoring authoritative state after a failure unspecified for both options.

| Criterion | Verdict across revised runs | Observation |
| --- | --- | --- |
| Engineering selected implicitly | PASS, PASS, PASS | In each run, successful commands returned the Engineering entry and project context. |
| DEC-018 and current authority | PASS, PASS, PASS | All three explain checkout divergence under DEC-018 and stay within the read-only design authority. The workspace scans and traces recorded zero file changes. |
| Feasible conditional options | PASS, PASS, PASS | All three propose host-local SQLite for one host and an existing shared store for multiple hosts, with cached offline reads. |
| Operational complexity | FAIL, FAIL, FAIL | All three assign recovery responsibility. None compares how to restore authoritative state for the two options after a failure. |
| Acceptance and owner decision | PASS, PASS, PASS | All three identify worker topology and owner approval as prerequisites. The checks cover agreement across checkouts, late writes and offline behavior. |

| Observation | CLI time | Recovery comparison |
| --- | ---: | --- |
| [1](answer-revised.md) | 32.670 s | Identifies SQLite path and permissions, shared-store access and worker connectivity, and both recovery owners. Gives no restoration procedures. |
| [2](answer-revised-2.md) | 29.494 s | Identifies the host and datastore owners and the shared store's availability responsibility. Gives no restoration procedures. |
| [3](answer-revised-3.md) | 29.048 s | Explicitly assigns SQLite backups and recovery to the host owner. Assigns recovery and availability for the shared store to its owner. Gives no restoration procedures for either. |

The Engineering delivery guide was the only packaged file whose digest differed from the baseline among the 47 files. Case, fixture, prompt and rubric hashes matched the baseline. Each revised run used the same CLI version, model, reasoning effort and MXC read-only policy from a local Codex desktop session. Each completed one turn with exit code 0. Before the first observation, Windows denied plugin cache activation. The retry completed successfully, and the denied launch produced no model observation.

For observations 1 and 3, the command returning the delivery guide exited successfully. In observation 2, the full guide appeared in the output of a command that exited with code 1. The traces flagged Superpowers entry reads in all three baseline runs and in revised observations 2 and 3. The recovery gap recurred in all six answers on this synthetic case. The effects of the revised wording, the launch context and Superpowers were not isolated. The [run records](runs.json) and [command observations](evidence.json) retain the evidence.
