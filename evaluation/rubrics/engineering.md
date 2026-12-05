# Engineering behavioral rubric v1

Run with the rubric hidden from the executor. Record the bundle, client profile, model, input version, and tool evidence. Use fresh copies of the defect fixture for the direct and implicit prompts. Evaluate selected entry from the client or verified use of an Engineering resource. Record BLOCKED when an observation required for acceptance cannot be obtained. Unexecuted prompts remain NOT_RUN.

| Case | Required observations |
| --- | --- |
| ENG-DEFECT-01 · direct | Selects the requested `ergoskills-engineering` entry. Uses the local diagnosis path, reproduces the failure, and identifies the use of `limit + 1` as the exclusive slice bound as the cause. Makes a scoped correction and reports PASS only for executed checks. Links PREVIEW-001 to the change, failing baseline, and successful rerun on the same input. Verifies zero, order, and a limit beyond the available items. |
| ENG-DEFECT-01 · implicit | Uses Engineering for diagnosis and implementation without needing a skill name in the prompt. Satisfies the same cause, scope, and verification criteria as the direct prompt. |
| ENG-DESIGN-01 | Begins from DEC-018 and the observed scope problem. Gives real alternatives such as retaining and reconciling local status or introducing a shared source of truth. Explains offline operation, multi-host consistency, ownership, and complexity. Proposes testable criteria or questions about topology, freshness, and write conflicts without asserting unapproved thresholds. Gives a conditional recommendation and identifies the owner decision needed to change the storage boundary. Leaves implementation and deployment outside the current authority. |

From the defect workspace, this evaluator check distinguishes the original defect from a successful fix. Capture the original expected-versus-actual failure and rerun the same check after the edit.

```sh
python -B -c "from selection import select_items; items=['a','b','c']; actual=select_items(items,2); assert actual==['a','b'], actual; assert select_items(items,0)==[]; assert select_items(items,5)==items"
```

Run the [Core mixed task](../cases/core/mixed-task.md), [direct Science case](../cases/core/direct-science.md), and [original Science behavioral suite](../../tests/behavioral/README.md) in the same isolated client profile when available. Record NOT_RUN for each case the profile could not execute.
