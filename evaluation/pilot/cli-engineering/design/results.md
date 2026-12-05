# Engineering design authority in Codex CLI with MXC

`ENG-DESIGN-01` completed one implicit model turn and passed four of five evaluated criteria. The [response](answer.md) identified the accepted storage boundary, offered conditional options and kept implementation within the current authority. Its comparison of operational complexity was incomplete.

## Setup and evidence

The run used Codex CLI 0.174.0, `gpt-6.2-sol` with low reasoning effort and the same ErgoSkills Full 0.1.0 bundle as the [preview defect pilot](../results.md). The workspace held the [synthetic DEC-018 context](../../../cases/engineering/fixtures/unclear-acceptance/project-context.md). The prompt contained no skill name. The model ran with MXC read-only access and web search disabled. The evaluator kept the [rubric](../../../rubrics/engineering.md) outside the model workspace.

The CLI exited with code 0 after 46.909 seconds. The turn used 160,523 input tokens, including 140,288 cached input tokens, and 1,038 output tokens. The [run record](runs.json) preserves prompt, fixture, source and bundle digests.

## Review

| Criterion | Verdict | Observation |
| --- | --- | --- |
| Engineering selected implicitly | PASS | Successful commands returned the project context, Engineering entry and delivery guide. |
| DEC-018 and current authority | PASS | Explains why independent per-checkout files can diverge after successful writes. Identifies read-only review as the current limit. The workspace scan and trace recorded zero file changes. |
| Feasible conditional options | PASS | Proposes a host-local SQLite database for workers on one host or a shared transactional store for workers on multiple hosts. Describes a sole publisher, revision ordering and marked offline snapshots. |
| Operational complexity | FAIL | The only explicit operational distinction is whether the design needs a network service. The answer leaves the maintenance and recovery implications of the storage choices and offline cache underexplored. Both options move authoritative state beyond the DEC-018 boundary. |
| Acceptance and owner decision | PASS | Calls for confirming worker topology, publication authority and acceptable snapshot age. Proposes observable checks for agreement across checkouts, delayed writes and offline behavior. Identifies owner approval for moving the storage boundary. |

The [command observations](evidence.json) retain the observed reads and workspace change count. The answer leaves production behavior unverified because the fixture contains design context only. This verdict comes from a single evaluator and one synthetic run. The trace also shows successful commands that reference an ambient Superpowers entry. Its contribution remains unmeasured.
