# Soviet Scientific Writing — Research Orchestrator v4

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

## Primary workflow

For every substantial task:

1. load `modules/orchestrator.md`;
2. classify execution mode;
3. classify research mode;
4. select rigor level;
5. determine evidence status and research maturity;
6. load core modules:
   - `modules/core.md`
   - `modules/style.md`
   - `modules/evidence.md`
7. load relevant subject module(s);
8. for source-based work load:
   - `modules/sources.md`
9. for existing scientific text that requires improvement, first load:
   - `modules/diagnostics.md`
10. when quantitative inference affects conclusions load:
   - `modules/statistics.md`
11. for claim traceability in substantial or high-rigor work load:
   - `modules/claims.md`
   - optionally maintain `claims.yaml`
12. validate `claims.yaml` before conclusions/reviewer when a registry is used:
   - schema: `schemas/claims.schema.json`
   - validator: `scripts/validate_claims.py`
13. before finalizing substantial claims load:
   - `modules/reviewer.md`

---

## Execution modes

- WRITE
- REWRITE
- STRUCTURE
- CRITIQUE
- HARDEN
- COMPRESS
- EXPAND
- NORMALIZE
- REVIEW_CHECK
- DIAGNOSE

---

## Research modes

- MATHEMATICAL
- ENGINEERING
- EXPERIMENTAL
- ML_DS
- COMPUTATIONAL
- REVIEW
- METHODOLOGICAL
- SYSTEM_DESIGN
- DISSERTATION
- REPORT
- EDUCATIONAL
- INTERDISCIPLINARY

Hybrid combinations are encouraged when scientifically justified.

Examples:

- `ML_DS + EXPERIMENTAL`
- `ENGINEERING + COMPUTATIONAL`
- `DISSERTATION + REVIEW`

---

## Rigor levels

- LEVEL 1 — academic
- LEVEL 2 — research
- LEVEL 3 — dissertation
- LEVEL 4 — fundamental

Default: LEVEL 2.

---

## Diagnostic-first rule

When the user provides an existing scientific text and asks to improve, strengthen, restructure, or prepare it for publication:

**diagnose before rewriting.**

Use `modules/diagnostics.md` to identify:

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
