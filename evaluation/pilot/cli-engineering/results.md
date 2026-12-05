# Engineering preview defect in Codex CLI with MXC

Both variants of `ENG-DEFECT-01` passed the [Engineering rubric](../../rubrics/engineering.md). They made the same one-line correction on separate copies of the fixture. The implicit request contained no skill name, and its trace recorded a successful read of the Engineering entry and diagnosis guide.

| Variant | Engineering resource used | Scoped fix | PREVIEW-001 | Duration | Input tokens | Cached input tokens | Output tokens |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| [Direct](direct-answer.md) | PASS | PASS | PASS | 42.324 s | 102,108 | 95,232 | 841 |
| [Implicit](implicit-answer.md) | PASS | PASS | PASS | 43.253 s | 161,542 | 126,720 | 985 |

Input totals include cached input. The [run records](runs.json) retain the input, source and build digests and CLI telemetry. Timing and token use describe the two observed runs.

The later [Engineering design pilot](design/results.md) evaluates a read-only architecture task under DEC-018.

## Setup

Both runs used Codex CLI 0.174.0 and `gpt-6.2-sol` with low reasoning effort. They used separate disposable workspaces in an interactive Windows session with the MXC workspace-write profile, approval policy set to never and web search disabled. Both used the same [defect fixture and requirements](../../cases/engineering/localized-defect.md). The direct prompt used the installed name `$ergoskills:ergoskills-engineering`. The implicit prompt requested the correction without naming any skill. Both used the native ErgoSkills Full 0.1.0 bundle already recorded in the [Science MXC pilot](../cli-science/mxc/results.md#run-setup). The runner verified all 47 installed files against the bundle receipt.

## Engineering activation

The [sanitized command observations](evidence.json) show that the direct run read the full diagnosis guide and the implicit run read the full Engineering entry and diagnosis guide. The rubric accepts verified use of an Engineering resource. These reads establish use of the Engineering path on this fixture. A separate router decision remains unverified.

## Preview verification

Python slices exclude their stop index. The old selector used `candidates[:limit + 1]`, which admitted a third item at a limit of two. Both runs traced the defect to that expression, linked the fix to `PREVIEW-001` and changed only `selection.py` to use `candidates[:limit]`. [fix.diff](fix.diff)

The evaluator ran the same three assertions in each workspace before and after the edit. The baseline exited with code 1 and returned `['a', 'b', 'c']` where `['a', 'b']` was expected. After the edit, the check exited with code 0 and verified the requested count, original order, zero limit and a limit beyond the available items. Replaying the captured patch on a fresh fixture reproduced the same transition.

The command summaries show a failing selector-related Python command followed by a successful one in each run. The exported evidence preserves their outcomes, and the final answers supply the descriptions of the model's own test cases. The verdict uses the independently executed assertions for the verified edge cases.

The pilot covers one direct and one implicit invocation of one synthetic defect. Design decisions, repeated implicit selection across cases and release readiness require additional evidence.
