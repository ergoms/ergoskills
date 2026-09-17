# Architecture

## Overview

The project separates orchestration, scientific logic, domain knowledge, diagnostics, and review.

```text
User task
   ↓
SKILL.md
   ↓
orchestrator.md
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
domain modules
   ↓
sources / diagnostics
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

- `claims.md`
- `statistics.md`
- `terminology.md`
- `notation.md`
- `dissertation_consistency.md`
- `source_verification.md`
- `figures.md`
- `dimensional_analysis.md`
- `proof_checker.md`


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
statistics
    ↓
claim eligibility
    ↓
reviewer
    ↓
final conclusions
```

The validation gate prevents structurally invalid registries, broken evidence references, and unsupported claims from propagating into final conclusions.
