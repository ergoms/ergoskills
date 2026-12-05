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

The [command observations](evidence.json) retain the successful reads and workspace change counts. One evaluator applied the same criterion to three responses on one synthetic case. The results show recurrence under this profile and fixture. Production behavior and the effect of any revised guidance require separate evidence.
