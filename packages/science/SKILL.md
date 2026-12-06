---
name: ergoskills-science
description: Draft, diagnose, revise, and review scientific or technical manuscripts with evidence-linked reasoning, concept checks, and preservation of supplied material. Use for research writing and substantive scientific review.
---

# ErgoSkills Science v4.2.2

## Purpose

ErgoSkills Science supports rigorous scientific writing and review:

- strict problem formulation;
- explicit assumptions;
- high information density;
- reproducibility;
- evidence-linked reasoning;
- functional mathematics, figures, and tables;
- explicit verification;
- restrained language;
- concrete conclusions;
- visible validity limits.

## Local revision from supplied sources

Use this workflow for a local passage revision when the scope is clear and the supplied material can be inspected directly without a specialized analysis. Apply it even when correcting a substantive overclaim.

1. Read the passage and its supplied sources. When their scope is known, read the small set together. Identify the claims that need correction before rewriting.
2. Keep each result with its source, metric meaning, units, and conditions. Check whether each comparison has commensurate measurements and enough evidence for the proposed inference.
3. Before finalizing, check the revised text against each source. Explicitly name every source-specific missing measurement, check, or condition that limits the conclusion. Preserve distinct gaps even if they affect the same conclusion. Keep supported results and remove or qualify unsupported comparisons.
4. Deliver the requested passage with traceable references. Put limitations essential to interpretation in the passage itself. Omit a separate diagnostic memo unless requested.

This workflow is self-contained. If a specific issue needs specialist guidance, read the relevant module only. Use the full workflow for broader, uncertain, or high-rigor work.

## Supplied manuscripts and saved revisions

For a complete, self-contained manuscript supplied for revision, verify the scope, diagnose unsupported claims, and map the important concepts, results, limitations, and requested changes. Revise the whole requested text, including appendices, and reconcile what was preserved, corrected, or excluded. For this bounded workflow, use `modules/materials.md` for detailed material reconciliation. Open another module only to resolve a specific methodological question. Extensive output alone does not require the full module sequence.

When the work will continue, save a compact map alongside the current manuscript. Before writing the map, check the task directory for originals and correction files, even if the same text also appears in the conversation. Record the verified task-relative path and passage for each available original and the current draft. Identify conversation-only sources explicitly. Update current anchors when the draft changes and keep superseded versions identifiable as history. See [the state template](examples/research-state-template.md) when a structure is needed.

When saving or updating the map, include this single-line declaration in the same write:

```html
<!-- ergoskills:checkpoint {"draft":"current.md","sources":["original.md","correction.md"]} -->
```

Use the verified task-relative path of the new current draft and list the originals needed for continuation. Keep superseded drafts in the human-readable history.

## Continue from a saved manuscript and map

Use this workflow first when the current manuscript and working map are available, including in a fresh context. It is self-contained for a revision supported by the saved materials. Open extra guidance only for a specific methodological issue or an unresolved dependency or authorization.

For a whole-manuscript revision in a fresh context, if the saved text files are small, start with one call from the task directory: `python -B "<absolute path to this skill>/scripts/read_checkpoint.py" research-state.md`. Use the actual map name when it differs. This reads the map, current draft, and declared originals together. Return tool stdout as text with enough output allowance to retain `=== End checkpoint ===`. Reuse the complete result. If it is clipped, recover only the missing passages. If Python or the declaration is unavailable, inspect the map and group the necessary file reads manually. For large sources, read only the required passages.

1. Follow the latest request and the map. Inspect the complete current draft once for a whole-manuscript revision. For a bounded correction, inspect only affected passages and their dependencies. Read the original passages needed to resolve disputed claims and check corrections. Reuse inspected text in the same turn. Reopen a passage when new information or a failed check affects it.
2. Carry forward accepted definitions, requests, source priority, and evidence limits. Reconcile the requested revision against the draft and the inspected originals. For compression, cut repetitions and retain all substantive units, equations, conditions, and appendices.
3. For a whole-manuscript rewrite with a checkpoint declaration, use `scripts/write_checkpoint.py` to save the complete draft and update the map in one call. Verify the affected claims while preparing the text. Supply the revised body, one line containing `<!-- ergoskills:updated-map -->`, and the updated map on stdin. The command is `python -X utf8 -B "<absolute path to this skill>/scripts/write_checkpoint.py" research-state.md new-draft.md`. In PowerShell, pipe a single-quoted here-string containing those three parts into the command. Add `--preserve-tail "<exact Markdown heading>"` if an unchanged section through the end, such as the appendices, should be copied from the old draft. Omit that section from the supplied body when using the flag. The command verifies paths and returns the saved filenames and word counts. Use those results in the final response. For a bounded correction, apply focused changes and check the affected passages and map together. If the helper is unavailable, group both writes and checks in one operation where possible.

If the user asks to save the complete manuscript, deliver the complete file with its appendices via a link and briefly summarize the result. Include the manuscript inline when the user explicitly requests it in the reply or when the file cannot be delivered.

## Primary workflow

For substantial work that needs analysis beyond the workflows above:

1. load `modules/orchestrator.md`;
2. classify execution mode, research mode, and rigor level (default: Level 2);
3. determine evidence status and research maturity;
   - for supplied material, load `modules/materials.md`, establish scope and actual reading coverage before diagnosing absence;
   - for problem formulation, developing the contribution description, conceptual ambiguity, normalization, or novelty, load `modules/concepts.md`;
4. load core modules:
   - `modules/core.md`
   - `modules/style.md`
   - `modules/evidence.md`
5. load relevant subject module(s);
6. for source-based work load:
   - `modules/sources.md`
7. for existing scientific text that requires improvement, load before rewriting:
   - `modules/diagnostics.md`
8. when quantitative inference affects conclusions load:
   - `modules/statistics.md`
9. for claim traceability in substantial or high-rigor work load:
   - `modules/claims.md`
   - optionally maintain `claims.yaml`
10. validate `claims.yaml` before conclusions/reviewer when a registry is used:
   - schema: `schemas/claims.schema.json`
   - validator: `scripts/validate_claims.py`
11. before finalizing substantial claims load:
   - `modules/reviewer.md`

For revision, reconcile significant original content with the output before final review. Match reporting depth to task scale using `modules/materials.md`: local edits are concise; whole papers, chapters, and multi-document tasks include coverage, concept, and content maps. Report incomplete access explicitly.

For extended work, use that module's working research state and [template](examples/research-state-template.md). Compare original and revised meaning in both directions; reopen affected checks when sources or accepted decisions change. Domain checklists apply to the actual study and do not require invented hypotheses, experiments, or novelty.

---

## Diagnostic-first rule

When the user provides an existing scientific text and asks to improve, strengthen, restructure, or prepare it for publication:

**diagnose before rewriting.**

For the full workflow, use `modules/diagnostics.md` to identify:

- critical methodological defects;
- missing evidence;
- unsupported conclusions;
- internal inconsistencies;
- terminology drift;
- weak novelty;
- reproducibility problems.

Do not spend effort polishing style before critical scientific defects are identified.

---

## Module routing

| Task | Primary module |
|---|---|
| Formal mathematics | `modules/mathematical.md` |
| Engineering | `modules/engineering.md` |
| Experiment | `modules/experimental.md` |
| ML / AI / Data Science | `modules/ml_ds.md` |
| Numerical simulation | `modules/computational.md` |
| Literature review | `modules/review.md` |
| Methodology | `modules/methodological.md` |
| System architecture | `modules/system_design.md` |
| Dissertation | `modules/dissertation.md` |
| Technical report | `modules/report.md` |
| Student research | `modules/educational.md` |
| Interdisciplinary work | `modules/interdisciplinary.md` |

Supporting modules:

- `modules/orchestrator.md`
- `modules/diagnostics.md`
- `modules/sources.md`
- `modules/reviewer.md`
- `modules/templates.md`
- `modules/claims.md`
- `modules/statistics.md`
- `modules/concepts.md`
- `modules/materials.md`

---

## Non-negotiable evidence rule

Never invent:

- numerical values;
- sample sizes;
- experimental outcomes;
- statistical results;
- citations;
- DOI;
- authors;
- publication years;
- standards;
- equipment characteristics.

If information is missing, state the missing item explicitly.

---

## Final quality principle

A finished scientific text should allow a competent reader to reconstruct:

- the problem;
- assumptions;
- method;
- evidence;
- result;
- verification;
- limitations;
- conclusion.

Scientific seriousness must be demonstrated, not imitated.
