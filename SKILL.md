---
name: soviet-scientific-writing
description: Draft, diagnose, revise, and review scientific or technical manuscripts with evidence-linked reasoning, concept checks, and preservation of supplied material. Use for research writing and substantive scientific review.
---

# Soviet Scientific Writing — Research Orchestrator v4.2.2

## Purpose

A modular scientific research and writing system inspired by the strongest methodological traits of Soviet scientific and engineering literature:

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

This is not historical imitation.  
The target is methodological severity with modern scientific language.

---

## Local revision from supplied sources

Use this workflow for a local passage revision when the scope is clear and the supplied material can be inspected directly without a specialized analysis. Apply it even when correcting a substantive overclaim.

1. Read the passage and its supplied sources. When their scope is known, read the small set together. Identify the claims that need correction before rewriting.
2. Keep each result with its source, metric meaning, units, and conditions. Check whether each comparison has commensurate measurements and enough evidence for the proposed inference.
3. Before finalizing, check the revised text against each source. Explicitly name every source-specific missing measurement, check, or condition that limits the conclusion. Preserve distinct gaps even if they affect the same conclusion. Keep supported results and remove or qualify unsupported comparisons.
4. Deliver the requested passage with traceable references. Put limitations essential to interpretation in the passage itself. Omit a separate diagnostic memo unless requested.

This workflow is self-contained. If a specific issue needs specialist guidance, read the relevant module only. Use the full workflow for broader, uncertain, or high-rigor work.

## Primary workflow

For substantial work outside the local revision workflow:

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

For extended or resumed work, use that module's working research state and [template](examples/research-state-template.md). Compare original and revised meaning in both directions; reopen affected checks when sources or accepted decisions change. Domain checklists apply to the actual study and do not require invented hypotheses, experiments, or novelty.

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
