# ErgoSkills Science architecture

## Overview

The [Science package](../packages/science/SKILL.md) separates orchestration, scientific logic, domain knowledge, diagnostics, and review. Paths in the diagram and layer descriptions are relative to `packages/science/`.

```text
User task
   ↓
SKILL.md
   ↓
modules/orchestrator.md
   ↓
classification
   ├── execution mode
   ├── research mode
   ├── rigor level
   ├── evidence status
   └── research maturity
   ↓
core + style + evidence
   ↓
materials / concepts (when relevant)
   ↓
domain modules
   ↓
sources / diagnostics
   ↓
revision + content reconciliation (when revising)
   ↓
reviewer
   ↓
final output
```

## Layer 1 — Router

`SKILL.md`

Provides the entry point and minimal routing logic.

It should remain significantly smaller than the combined domain modules.

## Layer 2 — Orchestrator

`modules/orchestrator.md`

Determines:

- what kind of task this is;
- whether diagnosis is needed;
- which modules are relevant;
- how strong the evidence requirements should be.

## Layer 3 — Core research rules

- `core.md`
- `style.md`
- `evidence.md`

These define rules shared by almost every scientific task.

## Layer 4 — Domain modules

Domain modules add discipline-specific checks without rewriting global behavior.

Examples:

- `ml_ds.md`
- `engineering.md`
- `mathematical.md`
- `computational.md`

## Layer 5 — Evidence and sources

`sources.md`

Controls literature use and citation integrity.

## Layer 6 — Diagnostics

`diagnostics.md`

Evaluates the manuscript before revision.

The key design choice is:

> detect scientific defects before polishing prose.

## Layer 7 — Reviewer

`reviewer.md`

Acts as the final skeptical pass.

## Module selection principle

Load the minimum sufficient module set.

Example:

```text
Existing ML paper
→ core
→ style
→ evidence
→ ml_ds
→ experimental
→ sources
→ diagnostics
→ reviewer
```

A mathematical proof does not need ML reproducibility rules.

## Future architecture

Potential future modules:

- `notation.md`
- `dissertation_consistency.md`
- `source_verification.md`
- `figures.md`
- `dimensional_analysis.md`
- `proof_checker.md`

## Concepts and supplied materials

`modules/concepts.md` defines working distinctions, a concept map, and contribution-identity checks. It is loaded for formulation, ambiguity, normalization, and novelty rather than every cosmetic edit.

It also guides substantive development of each artifact description, distinguishing specification, implementation, and validation. Related sections and appendices must be inspected before relabeling a contribution from an isolated paragraph.

`modules/materials.md` owns intake, reading coverage, version conflicts, and original-to-output reconciliation. It activates for supplied material. Reading scope precedes absence judgments; content reconciliation precedes final review. The claim registry complements this map but cannot discover important content never entered into it.

Accepted user/reviewer corrections remain part of the material context across turns. A compact request-to-change map records closure; changed facts and definitions propagate to affected abstracts, formulas, tables, citations, and conclusions. The final reviewer checks both consistency and delivery of the requested target text. Templates remain optional composition aids rather than evidence that a study has novelty or a research gap.

For extended work, the [research-state template](../packages/science/examples/research-state-template.md) provides a task-owned Markdown checkpoint, without extending the claims schema or requiring an application-specific storage API. Resumption checks source/output identity, applies partial version replacements, and reopens affected checks. When file persistence is unavailable, a continuation note retains the same bounded record without claiming durable storage.

The active state is an index of decisions and open work, separate from a detailed audit. The ordinary-article target of roughly 300–600 words is a soft budget; critical constraints take priority. Stable IDs and source/draft locations support compactness without claiming that a summary covers unread originals.

The meaning comparison in `materials.md` checks original-to-output dispositions and output-to-source support. It covers identity, polarity, logical force, scope, magnitude, research maturity, reasoning, and attribution. It is a scientific review procedure, not an automatic semantic equivalence checker. Registry validity or unchanged numerical strings cannot replace it.

Domain lists are conditional on the study and task. Descriptive experiments do not require an invented hypothesis; an essential final equation need not be referenced again; unresolved scientific questions do not prevent independent local editing. Reviewer findings require source anchors and reasons, and distinguish errors, unknowns, and optional suggestions.

Local edits require the affected passage and necessary context, with concise reporting. Whole papers, chapters, and multi-document tasks include coverage, concept, and substantive-change maps. The agent selects available readers without requiring a platform-specific dependency; inaccessible content remains explicitly unassessed.


## Claim Registry Layer

`modules/claims.md` and `claims.yaml` provide a traceability layer between evidence and conclusions.

```text
source / experiment
      ↓
    result
      ↓
    claim
      ↓
 conclusion / novelty / defended proposition
```

The registry is especially useful for:

- dissertation work;
- peer-review preparation;
- causal claims;
- novelty claims;
- large manuscripts;
- multi-experiment studies.

It is activated selectively by the orchestrator rather than for every small writing task.


## Statistical Validation Layer

`modules/statistics.md` sits between raw evidence and the Claim Registry.

```text
experiment / data
      ↓
   evidence
      ↓
  statistics
      ↓
    claim
      ↓
 conclusion
```

The statistical validator may downgrade a claim when:

- uncertainty is too large;
- design assumptions are violated;
- pseudo-replication is present;
- significance is misinterpreted;
- repeated model runs are unstable;
- test-set leakage invalidates evaluation.

The Claim Registry therefore stores not only evidence references, but also statistical validation state when relevant.


## Claim Registry Validation Gate

When `claims.yaml` is present, the validation path is:

```text
claims.yaml
    ↓
JSON Schema
    ↓
cross-reference / semantic validator
    ↓
recorded statistical-status checks
    ↓
claim eligibility
    ↓
reviewer
    ↓
final conclusions
```

The validation gate rejects structural errors before semantic processing. Semantic checks cover ID/reference consistency, evidence roots, cycles, blocked dependencies, and conclusion eligibility. Statistical assessment occurs in the writing workflow and updates registry state before this gate; the Python program checks recorded statuses and does not recompute statistics. Revalidate after review changes the registry.

E0–E5 remain supported for empirical evidence. `NOT_APPLICABLE` permits a reasoned non-empirical evidence basis without waiving support checks. Compatibility-mode external references produce warnings. Registry validity alone does not establish scientific truth, completeness of the source corpus, or preservation of manuscript content.

## Verification boundaries

Automated checks cover registry structure/relationships and package consistency. Behavioral evaluation inspects actual writing outputs using raw synthetic tasks and a separate rubric; the sequential task includes a partial source correction and a fresh-context continuation through saved files. Neither route implements automatic semantic equivalence, source retrieval, proof verification, or reliable file extraction. Current executed checks and their limitations are recorded in [VALIDATION_REPORT.md](VALIDATION_REPORT.md), with behavioral evidence in [RESULTS.md](../tests/behavioral/RESULTS.md).
