# Soviet Scientific Writing

[Русская версия](README_RU.md)

A modular research and scientific-writing skill inspired by the strongest methodological traits of Soviet scientific and engineering literature.

The project is not intended to reproduce archaic language, bureaucratic phrasing, or historical aesthetics. Its purpose is to reproduce a stricter research discipline:

- explicit problem formulation;
- stable terminology;
- visible assumptions and limitations;
- evidence-linked reasoning;
- reproducibility;
- quantitative conclusions;
- rigorous use of equations, figures, and tables;
- internal scientific review;
- diagnostic-first revision.

In short:

> A scientific research orchestrator for drafting, diagnosing, strengthening, and reviewing academic and technical work in a strict engineering-academic style.

---

## Why this project exists

Many AI-generated academic texts look scientific without being scientifically strong.

Typical problems include:

- vague research objectives;
- conclusions that are stronger than the evidence;
- hidden assumptions;
- decorative citations;
- weak reproducibility;
- inconsistent terminology;
- generic "novelty" statements;
- results mixed with interpretation;
- literature reviews written as lists of authors;
- polished prose masking methodological gaps.

`Soviet Scientific Writing` is designed to attack these problems structurally.

The system treats scientific writing not as a stylistic task, but as a research workflow.

---

## Core idea

The canonical research chain is:

**Object → Subject → Problem → Goal → Tasks → Definitions → Assumptions → Model → Method → Experiment / Calculation → Result → Verification → Limitations → Conclusions**

The skill attempts to preserve that chain throughout the work.

Scientific seriousness should come from:

**structure + evidence + precision**

—not from heavy language.

---

## Features

### Research orchestrator

`modules/orchestrator.md` determines:

- execution mode;
- research type;
- rigor level;
- evidence status;
- current research maturity;
- which modules should be loaded;
- whether diagnostics should run before rewriting.

This prevents the system from applying every rule to every task.

### Diagnostic-first revision

`modules/diagnostics.md` evaluates an existing manuscript before rewriting it.

It checks:

- research problem;
- object and subject;
- goal and tasks;
- hypothesis;
- terminology;
- assumptions;
- method;
- evidence;
- experiment;
- statistics;
- literature;
- novelty;
- results;
- discussion;
- limitations;
- conclusions.

Diagnostic statuses:

- `OK`
- `PARTIAL`
- `MISSING`
- `CONFLICT`

Severity levels:

- `CRITICAL`
- `MAJOR`
- `MODERATE`
- `MINOR`





### Statistical validator

`modules/statistics.md` checks whether quantitative evidence actually supports the claims made in the manuscript.

It evaluates:

- unit of analysis;
- sample size;
- independence;
- repeated measurements;
- uncertainty;
- effect size;
- paired vs unpaired design;
- multiple comparisons;
- missing data;
- outlier handling;
- regression/correlation assumptions;
- equivalence and non-inferiority claims;
- ML run-to-run variability;
- test-set leakage.

The validator is integrated with the Claim Registry.

If statistical evidence is weak, affected claims can be downgraded:

```text
SUPPORTED
→ PARTIALLY_SUPPORTED
→ UNSUPPORTED
```

Typical flow:

```text
evidence
→ statistics
→ claims
→ reviewer
→ conclusions
```


### Claim registry

`modules/claims.md` adds scientific traceability.

The registry records:

- claim ID;
- statement;
- claim type;
- evidence;
- evidence strength;
- scope;
- limitations;
- manuscript location;
- dependent conclusions;
- whether the claim is allowed in final conclusions.

A machine-readable template is provided in [`claims.yaml`](claims.yaml).

Typical chain:

```text
evidence
→ result
→ claim
→ conclusion
```

For dissertation-grade work:

```text
task
→ result
→ claim
→ novelty
→ defended proposition
→ conclusion
```

The registry helps detect unsupported conclusions, scope inflation, causal inflation, and novelty claims without sufficient prior-art comparison.


### Internal scientific reviewer

`modules/reviewer.md` performs a skeptical review before finalization.

It searches for:

- unsupported claims;
- weak logical transitions;
- hidden assumptions;
- overclaimed causality;
- weak novelty;
- reproducibility gaps;
- conclusions not traceable to evidence.

### Source discipline

`modules/sources.md` defines how to work with literature and citations:

- primary vs secondary sources;
- field-level synthesis;
- contradictory literature;
- source relevance;
- citation-function mapping;
- research-gap construction;
- prohibition of fabricated references.

### Domain-specific modes

The system contains dedicated modules for:

- mathematics;
- engineering;
- experiments;
- machine learning and Data Science;
- numerical simulation;
- literature reviews;
- methodology;
- system architecture;
- dissertations;
- technical reports;
- student research;
- interdisciplinary work.

---

## Repository structure

```text
soviet-scientific-writing/
├── SKILL.md
├── README.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── claims.yaml
├── docs/
│   └── ARCHITECTURE.md
├── examples/
│   ├── diagnostic-example.md
│   └── ml-paper-workflow.md
└── modules/
    ├── orchestrator.md
    ├── diagnostics.md
    ├── core.md
    ├── style.md
    ├── evidence.md
    ├── sources.md
    ├── reviewer.md
    ├── claims.md
    ├── statistics.md
    ├── templates.md
    ├── mathematical.md
    ├── engineering.md
    ├── experimental.md
    ├── ml_ds.md
    ├── computational.md
    ├── review.md
    ├── methodological.md
    ├── system_design.md
    ├── dissertation.md
    ├── report.md
    ├── educational.md
    └── interdisciplinary.md
```

---

## Execution modes

The orchestrator can select one or more execution modes.

| Mode | Purpose |
|---|---|
| `WRITE` | Draft new scientific text |
| `REWRITE` | Rewrite supplied text |
| `STRUCTURE` | Build article/chapter architecture |
| `CRITIQUE` | Identify weaknesses |
| `HARDEN` | Increase scientific rigor |
| `COMPRESS` | Reduce length without losing scientific content |
| `EXPAND` | Develop missing reasoning |
| `NORMALIZE` | Unify terminology, notation, and style |
| `REVIEW_CHECK` | Simulate scientific peer review |
| `DIAGNOSE` | Evaluate the research structure before revision |

---

## Research modes

| Mode | Intended use |
|---|---|
| `MATHEMATICAL` | Formal models, proofs, optimization |
| `ENGINEERING` | Technical systems and engineering analysis |
| `EXPERIMENTAL` | Laboratory and field experiments |
| `ML_DS` | ML, DL, LLMs, CV, NLP, Data Science |
| `COMPUTATIONAL` | Numerical simulation, FEM, CFD, Monte Carlo |
| `REVIEW` | Literature reviews and analytical surveys |
| `METHODOLOGICAL` | Procedures, protocols, evaluation methods |
| `SYSTEM_DESIGN` | Software and systems architecture |
| `DISSERTATION` | Dissertation-grade research |
| `REPORT` | R&D and technical reports |
| `EDUCATIONAL` | Coursework, bachelor/master theses |
| `INTERDISCIPLINARY` | Cross-domain research |

Hybrid modes are supported.

Examples:

```text
ML_DS + EXPERIMENTAL
ENGINEERING + COMPUTATIONAL
DISSERTATION + REVIEW
```

---

## Rigor levels

The system uses four rigor levels.

### Level 1 — Academic

Suitable for student papers and introductory research.

### Level 2 — Research

Suitable for conferences, journal papers, and serious R&D.

### Level 3 — Dissertation

Adds explicit novelty, defended propositions, validity arguments, and stronger consistency checks.

### Level 4 — Fundamental

Adds deeper formalization, boundary analysis, sensitivity, stability, and stronger applicability constraints.

Default: `LEVEL 2`.

---

## Typical workflows

### Existing research paper

```text
orchestrator
→ diagnostics
→ domain module
→ sources / evidence
→ harden / rewrite
→ reviewer
→ finalization
```

### New paper

```text
orchestrator
→ problem formulation
→ research mode
→ evidence requirements
→ structure
→ section drafting
→ reviewer
→ finalization
```

### Dissertation chapter

```text
orchestrator
→ diagnostics
→ dissertation
→ subject module
→ source verification
→ novelty check
→ reviewer
→ chapter conclusions
```

### ML / Data Science paper

```text
orchestrator
→ ml_ds
→ experimental
→ sources
→ leakage / split / baseline / metrics checks
→ ablation / error analysis
→ reviewer
```

---

## Diagnostic mode

Diagnostic mode is deliberately separated from rewriting.

The system first asks:

1. What is already present?
2. What is missing?
3. What is weak?
4. What is inconsistent?
5. What cannot yet be justified?
6. What should be repaired first?

Example output:

```text
Research problem: OK
Hypothesis: MISSING — MAJOR
Method: PARTIAL — MAJOR
Reproducibility: PARTIAL — MAJOR
Novelty: PARTIAL — MODERATE
Conclusions: CONFLICT — CRITICAL
```

The recommended repair order is:

```text
scientific problem
→ unsupported claims
→ method
→ evidence
→ internal consistency
→ novelty
→ limitations
→ conclusions
→ terminology
→ style
```

The system therefore avoids polishing weak methodology.

---

## Evidence strength

The diagnostic system can internally classify evidence strength:

| Level | Meaning |
|---|---|
| `E0` | Assertion / opinion |
| `E1` | Theoretical rationale |
| `E2` | Single observation or experiment |
| `E3` | Repeated experiment |
| `E4` | Statistically robust result |
| `E5` | Independent verification / replication |

This is used to calibrate wording.

For example:

```text
E0–E1 → "предполагается"
E2    → "наблюдается"
E3    → "показано в серии экспериментов"
E4    → "устойчиво подтверждается"
E5    → "подтверждено независимой проверкой"
```

---

## Example: weak vs rigorous formulation

Weak:

> The proposed method demonstrates high efficiency and significantly improves model performance.

Stronger:

> On the test sample, the proposed method achieved a macro-F1 score of 0.842 compared with 0.801 for the baseline. The improvement was observed across five independent runs; the mean difference was 0.039 with a standard deviation of 0.006.

The skill prefers the second form because it states:

- metric;
- baseline;
- repeated evaluation;
- magnitude;
- uncertainty.

---

## Scientific novelty

The project avoids treating novelty as an adjective.

Preferred model:

```text
known approach
→ limitation
→ proposed difference
→ demonstrated effect
```

Example:

> Unlike methods based on a fixed competency set, the proposed model allows the competency hypergraph to change dynamically when new labor-market requirements are introduced.

Claims such as "for the first time" should only be used when the literature review actually supports them.

---

## ML / AI mode

The ML/DS module checks, where relevant:

- dataset provenance;
- sample size;
- class distribution;
- missing values;
- data leakage;
- train/validation/test separation;
- baseline quality;
- metric suitability;
- random seed;
- repeated runs;
- confidence intervals;
- hyperparameters;
- hardware/software environment;
- ablation studies;
- error analysis;
- failure cases;
- reproducibility.

It explicitly discourages conclusions such as:

> The model achieved high accuracy.

without a metric, baseline, and evaluation protocol.

---

## Engineering mode

The engineering module emphasizes:

- physical meaning;
- dimensions and units;
- parameter ranges;
- tolerances;
- design criteria;
- operating conditions;
- safety margins;
- validation;
- boundary regimes.

Instead of:

> The design is sufficiently reliable.

prefer:

> Under a design load of 12 kN, the maximum stress is 143 MPa, which remains below the allowable value of 180 MPa.

---

## Literature review mode

The review module discourages author-by-author catalogues.

Instead of:

```text
Ivanov studied...
Petrov proposed...
Sidorov investigated...
```

prefer:

```text
Existing approaches can be divided into three groups...
```

Each group should be described through:

- principle;
- representative approaches;
- strengths;
- limitations;
- unresolved issue.

The review should end with a research gap that directly motivates the current study.

---

## Non-negotiable anti-hallucination rule

The skill must never invent:

- numerical values;
- sample sizes;
- experimental results;
- citations;
- DOI identifiers;
- authors;
- publication years;
- standards;
- equipment specifications;
- statistical results.

When required information is missing, it should say so explicitly.

Example:

```text
[необходимо указать размер тестовой выборки]
```

or:

> Исходных данных недостаточно для количественного вывода.

---

## Installation

The repository is intentionally tool-agnostic.

The simplest integration pattern is:

1. Make `SKILL.md` available to the agent.
2. Allow the agent to read files from `modules/`.
3. Instruct the agent to follow the routing rules in `SKILL.md`.
4. Load only the modules relevant to the current task.

For platforms that support skill folders or reusable agent instructions, use the repository root as the skill package.

---

## Minimal usage instruction

A minimal instruction to the model can be:

```text
Use the Soviet Scientific Writing skill.
First run the research orchestrator.
If I provide an existing scientific text, diagnose it before rewriting.
Use the relevant domain modules and perform the reviewer pass before finalizing.
Do not invent missing scientific evidence.
```

---

## Design philosophy

The project is based on five priorities:

1. **Precision over expressiveness**
2. **Structure over rhetoric**
3. **Evidence over declaration**
4. **Verification over confidence**
5. **Explicit limitations over unsupported generalization**

---

## Project status

Current version: **v4.1.0**

Implemented:

- modular architecture;
- orchestrator;
- diagnostic mode;
- source discipline;
- internal reviewer;
- multiple research modes;
- multiple rigor levels;
- scientific templates.

Planned directions:

- claim registry;
- statistical validator;
- dissertation consistency validator;
- terminology registry;
- notation registry;
- statistical reviewer;
- source-verification workflow;
- figure/table design module;
- proof checker;
- dimensional-analysis module.

---

## Contributing

Contributions are welcome.

See [CONTRIBUTING.md](CONTRIBUTING.md).

Useful contribution areas include:

- domain-specific scientific modules;
- reproducibility checks;
- statistical review;
- dissertation validation;
- new diagnostic rules;
- examples from real research workflows.

---

## License

MIT License. See [LICENSE](LICENSE).

---

## Short description

> A modular scientific research orchestrator for drafting, diagnosing, strengthening, and reviewing academic and technical work in a strict evidence-driven style inspired by Soviet scientific and engineering methodology.


## Claim registry validation

The repository includes a formal validation layer for `claims.yaml`:

```text
schemas/claims.schema.json
scripts/validate_claims.py
docs/CLAIMS_VALIDATION.md
```

Run:

```bash
python scripts/validate_claims.py claims.yaml \
  --schema schemas/claims.schema.json
```

Validation checks required fields, accepted values, global ID uniqueness, evidence/dependency references, conclusion support, and the prohibition on unsupported claims entering final conclusions.
