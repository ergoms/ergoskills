# Soviet Scientific Writing

[ErgoSkills](../README.md)

[Русская версия](SCIENTIFIC_WRITING_RU.md)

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

The skill uses this chain where it fits the task. A review chapter need not introduce a new method; a formal proof does not require an experiment; a descriptive measurement need not test a hypothesis.

Scientific seriousness should come from:

**structure + evidence + precision**

—not from heavy language.

---

## Features

### Concept identity and material coverage

[`modules/concepts.md`](../modules/concepts.md) distinguishes approach, principle, method, applied methodology, methodology, procedure, algorithm, model, system, architecture, and technology using working definitions and disciplinary context. It checks whether the named contribution is actually described and evaluated.

[`modules/materials.md`](../modules/materials.md) records supplied documents and versions, actual reading coverage, inaccessible content, and unresolved conflicts. Revision accounts for significant facts, formulas, references, limitations, and author contributions as preserved, moved, corrected, or excluded with a reason. Important content omitted from the claim registry must still be checked.

Local edits receive concise reporting. Full papers, chapters, and multi-document tasks include coverage, central-concept, and substantive-change maps. An unread appendix is an assessment gap, not proof that the research lacks the information.

Version 4.2.1 adds guidance for developing each contribution type, closing earlier user/reviewer requests across affected sections, and delivering the complete requested revision. Templates respect the existing material and do not presume novelty or an unresolved research gap. Source support is traced to inspected passages; statistical review distinguishes dispersion from uncertainty of a comparison.

Version 4.2.2 adds a [working research-state template](../examples/research-state-template.md) for extended tasks and resumption. It records source/output versions, accepted definitions, request closure, and remaining checks. Source changes reopen affected judgments; a state note never replaces reading the originals. Revision compares meaning in both directions, including lost negation, changed scope, unsupported additions, and unjustified weakening. Reviewer findings identify a location, basis, consequence, and repair, separating errors from optional improvements.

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
- `NOT_ASSESSED` — coverage or information does not permit assessment
- `NOT_APPLICABLE` — the requirement does not apply, with a reason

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

A machine-readable template is provided in [`claims.yaml`](../claims.yaml).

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
├── README_RU.md
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── VALIDATION_REPORT.md
├── VERSION
├── manifest.json
├── requirements.txt
├── claims.yaml
├── .github/workflows/validate-claims.yml
├── docs/
│   ├── ARCHITECTURE.md
│   └── CLAIMS_VALIDATION.md
├── examples/
│   ├── claim-registry-example.md
│   ├── diagnostic-example.md
│   ├── ml-paper-workflow.md
│   ├── research-state-template.md
│   └── statistical-validation-example.md
├── schemas/claims.schema.json
├── scripts/validate_claims.py
├── tests/
│   ├── smoke_validate_claims.py
│   ├── test_package.py
│   └── behavioral/
│       ├── README.md
│       ├── RESULTS.md
│       ├── cases.md
│       └── sequential/
│           ├── step-1.md
│           ├── step-2.md
│           └── step-3.md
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
    ├── concepts.md
    ├── materials.md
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
→ materials / concepts as relevant
→ diagnostics
→ domain module
→ sources / evidence
→ harden / rewrite
→ content reconciliation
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
→ novelty check when claimed or required by the chapter's role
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

Diagnosis precedes substantive rewriting and may remain internal or concise for a local edit. It does not require a separate user approval turn before an already requested revision.

The system first asks:

1. What is already present?
2. What is missing?
3. What is weak?
4. What is inconsistent?
5. What cannot yet be justified?
6. What should be repaired first?

Example output for a study that claims to test a hypothesis:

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

The system identifies methodological limitations before changing affected claims. Independent editorial improvements can proceed while those limitations remain explicit.

---

## Evidence strength

For empirical claims, the diagnostic system can use:

| Level | Meaning |
|---|---|
| `E0` | Assertion / opinion |
| `E1` | Theoretical rationale |
| `E2` | Single observation or experiment |
| `E3` | Repeated experiment |
| `E4` | Statistically robust result |
| `E5` | Independent verification / replication |

This is used to calibrate wording after inspecting actual evidence. It is not a universal ranking of research types. Formal proofs and other non-empirical justifications can use `evidence_level: NOT_APPLICABLE`, with a reason in `notes` and appropriate proof/source links. The optional dictionary description does not replace claim-specific reasoning, and the value does not waive evidence or conclusion checks.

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

Stronger, using illustrative values rather than reported research data:

> Across five independent paired evaluations, mean macro-F1 was 0.842 for the proposed method and 0.801 for the baseline. The mean paired difference was 0.041, with a sample standard deviation of the paired differences of 0.006. Uncertainty of the mean difference and practical significance were not assessed.

The skill prefers the second form because it states:

- metric;
- baseline;
- repeated evaluation;
- magnitude;
- variability and the limits of the uncertainty assessment.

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
- unresolved issues, if supported by the reviewed evidence.

The review should end with a bounded synthesis of what is solved, unresolved, or not assessable. State a research gap only when it follows from the reviewed literature and matters to the current problem; do not invent one when existing solutions meet the stated conditions.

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

Keep the modules and supporting resources with `SKILL.md`; the entry point alone is not the complete skill. Python dependencies are needed for the optional registry validator and automated package checks, not for reading the writing instructions. From the repository root, install the existing requirements with `python -m pip install -r requirements.txt`.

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

## Continuing a manuscript revision

For extended work, the agent can save a task-owned `research-state.md` using the [template](../examples/research-state-template.md). Keep this note with the current manuscript and original materials. It records source priority, accepted definitions, completed requests, and unresolved checks; it does not replace those files or make inaccessible content assessed. For an ordinary article, the active note aims for roughly 300–600 words, with detailed reconciliation kept separately when needed.

Example continuation request:

```text
Resume from research-state.md and inspect the named sources and current draft.
The attached correction replaces only table 1; the appendices remain authoritative.
Update all affected passages, retain earlier accepted corrections and limitations,
and return the complete revised manuscript plus the updated working state.
```

When files cannot be saved, the agent provides a bounded continuation note without claiming durable storage. Local paragraph edits do not require a full research-state report.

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

Current version: **v4.2.2**

Implemented:

- modular architecture;
- orchestrator;
- diagnostic mode;
- source discipline;
- internal reviewer;
- multiple research modes;
- multiple rigor levels;
- scientific templates;
- concept identity and contribution checks;
- material coverage and content preservation;
- resumable working state and two-way comparison of manuscript meaning;
- claim registry and structural/dependency validation;
- statistical diagnostics and reviewer integration.

Planned directions:

- dissertation consistency validator;
- notation registry;
- source-verification workflow;
- figure/table design module;
- proof checker;
- dimensional-analysis module.

---

## Contributing

Contributions are welcome.

See [CONTRIBUTING.md](../CONTRIBUTING.md).

Useful contribution areas include:

- domain-specific scientific modules;
- reproducibility checks;
- statistical review;
- dissertation validation;
- new diagnostic rules;
- examples from real research workflows.

---

## License

MIT License. See [LICENSE](../LICENSE).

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

Version 4.2 also detects self-reference, cycles through claims/results, unrooted evidence chains, and transitive blocked dependencies. It returns structured failures for malformed input. External sources without a non-empty catalog are allowed with warnings; their existence/content is not verified. See [validation contracts and compatibility](../docs/CLAIMS_VALIDATION.md).

Since 4.2.1, duplicate YAML keys and recursive YAML merges produce a loading error instead of silently discarding conflicting entries. Safe anchors and explicit overrides of merged defaults remain supported.

Run all automatic checks:

```bash
python -m unittest discover -s tests -p "*.py" -v
```

CI runs the registry and test suite. [Synthetic behavioral tasks](../tests/behavioral/README.md) are evaluated separately; passing Python checks does not establish scientific writing quality. See [actual validation results](../VALIDATION_REPORT.md).

The recorded v4.2.2 evaluation on 2026-09-29 passed 23 automated test methods, 13 standalone behavioral cases, and all three retest stages of one sequential case. The preliminary sequential run exposed an oversized working state and led to a compact-state refinement. [Observed responses and limitations](../tests/behavioral/RESULTS.md) distinguish the initial observation from the retest. Real manuscripts, PDF/OCR extraction, forced context compaction, and repeated-run reliability remain untested.
