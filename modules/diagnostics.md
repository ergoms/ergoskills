# DIAGNOSTICS Mode

Diagnostics is a pre-writing and pre-revision mode for scientific texts.

Its purpose is to determine the actual state of a work before rewriting it.

Do not use diagnostics merely to produce generic criticism.  
The result must identify structural, methodological, evidential, and stylistic defects and their repair priority.

---

# 1. Diagnostic Principle

The diagnostic process answers:

1. What is already present?
2. What is missing?
3. What is weak?
4. What is internally inconsistent?
5. What cannot yet be justified?
6. What should be repaired first?

The mode should distinguish between:

- absence;
- weakness;
- inconsistency;
- ambiguity;
- unsupported claim;
- formatting/style issue.

---

# 2. Diagnostic Scale

Use four statuses:

- **OK** — sufficiently developed.
- **PARTIAL** — present, but incomplete or weak.
- **MISSING** — absent.
- **CONFLICT** — contradicts another part of the work.

Optionally use severity:

- CRITICAL
- MAJOR
- MODERATE
- MINOR

---

# 3. Core Diagnostic Matrix

Evaluate the following blocks.

## A. Research problem

Check:
- Is the problem explicitly stated?
- Is it researchable?
- Is it narrower than the general topic?
- Does the problem logically follow from the literature or practical contradiction?

## B. Object and subject

Check:
- Are both defined?
- Are they distinct?
- Is the subject actually a property/aspect/process within the object?

## C. Goal

Check:
- Does the goal describe the scientific result rather than an activity?
- Is it achievable by the stated tasks?

Bad:
> Изучить методы...

Better:
> Разработать и проверить метод ...

## D. Tasks

Check:
- Does each task contribute directly to the goal?
- Are tasks non-duplicative?
- Is there a corresponding result for every task?

## E. Hypothesis

Check:
- Is a hypothesis needed?
- Is it testable?
- Can the method actually test it?
- Is the conclusion linked to it?

## F. Terminology

Check:
- Are key terms defined?
- Are terms used consistently?
- Are synonyms causing conceptual drift?

## G. Assumptions

Check:
- Are assumptions explicit?
- Are they justified?
- Do conclusions exceed those assumptions?

## H. Method

Check:
- Is the method described sufficiently?
- Is it reproducible?
- Are inputs and outputs clear?
- Is the method appropriate to the question?

## I. Evidence

Check:
- What evidence supports each major claim?
- Are major conclusions quantitative where possible?
- Are there unsupported claims?

## J. Experiment

Check:
- objective;
- variables;
- controls;
- sample;
- equipment/software;
- repetitions;
- exclusions;
- uncertainty;
- processing.

## K. Statistics

Check where relevant:
- sample size;
- distribution assumptions;
- variance;
- confidence intervals;
- repeated runs;
- statistical tests;
- effect size;
- multiple comparison risks.

## L. Literature

Check:
- primary sources;
- recency where appropriate;
- foundational sources;
- contradictory findings;
- unsupported generalizations;
- fake or incomplete references.

## M. Novelty

Check:
- Is novelty actually stated?
- Is it different from practical significance?
- Is it supported by comparison with prior work?
- Is it a genuine scientific contribution?

## N. Results

Check:
- Are results separated from interpretation?
- Are numbers present?
- Are results traceable to method/experiment?
- Are negative findings hidden?

## O. Discussion

Check:
- Are results explained?
- Are alternatives considered?
- Are discrepancies with literature discussed?

## P. Limitations

Check:
- validity range;
- dataset/population limits;
- model assumptions;
- experimental constraints;
- computational constraints;
- generalization risks.

## Q. Conclusions

Check:
- Does each conclusion follow from evidence?
- Is each task reflected in conclusions?
- Are conclusions stronger than the results?
- Are there generic summary statements instead of results?

---

# 4. Dissertation Consistency Diagnostic

For dissertation-grade work, construct the chain:

**Problem → Goal → Tasks → Chapters → Results → Novelty → Defended propositions → Conclusions**

Check every link.

Flag:
- task without result;
- result not linked to any task;
- novelty not supported by chapter results;
- defended proposition absent from conclusions;
- chapter unrelated to goal.

Example diagnostic:

> Задача 3 сформулирована во введении, однако в выводах отсутствует результат, однозначно соответствующий этой задаче.

---

# 5. Claim-Level Diagnostic

For major claims, construct internally:

| Claim | Type | Evidence | Status |
|---|---|---|---|
| X improves Y | result | experiment 2 | supported |
| X causes Y | causal claim | correlation only | unsupported |
| Method is novel | novelty | no literature comparison | unsupported |

Do not expose a full claim table unless useful, but use it to detect overclaiming.

---

# 6. Evidence Strength Levels

Optionally classify evidence:

- E0 — assertion / opinion;
- E1 — theoretical rationale;
- E2 — single observation / experiment;
- E3 — repeated experiment;
- E4 — statistically robust result;
- E5 — independent verification / replication.

Do not automatically present E-levels unless the user requests them. Use them internally to calibrate language.

Language calibration:

- E0–E1: "предполагается", "может быть связано";
- E2: "наблюдается";
- E3: "показано в серии экспериментов";
- E4: "устойчиво подтверждается";
- E5: "подтверждено независимой проверкой".

---

# 7. Diagnostic Output Format

Default concise format:

## Общая оценка состояния
Short factual summary.

## Критические проблемы
Only defects that invalidate or seriously weaken conclusions.

## Существенные проблемы
Issues that must be repaired for publication-grade quality.

## Вторичные проблемы
Structure, terminology, readability, formatting.

## Отсутствующие данные
Explicit list of missing evidence or parameters.

## Рекомендуемый порядок исправления
A numbered repair sequence.

---

# 8. Diagnostic Scorecard

When useful, show:

| Block | Status | Severity | Comment |
|---|---|---|---|
| Problem | OK | — | clearly stated |
| Hypothesis | MISSING | MAJOR | no testable hypothesis |
| Method | PARTIAL | MAJOR | parameters omitted |
| Reproducibility | PARTIAL | MAJOR | seed/software versions absent |
| Conclusions | CONFLICT | CRITICAL | stronger than results |

Do not use an arbitrary numeric score unless the user explicitly requests scoring.

---

# 9. Mode-Specific Diagnostics

## ML_DS

Check:
- leakage;
- train/test contamination;
- baseline quality;
- metric suitability;
- imbalance;
- seed/repeated runs;
- statistical stability;
- ablation;
- error analysis;
- reproducibility.

## ENGINEERING

Check:
- units;
- tolerances;
- safety factors;
- physical plausibility;
- operating conditions;
- boundary regimes;
- validation.

## COMPUTATIONAL

Check:
- equations;
- initial/boundary conditions;
- solver;
- convergence;
- mesh/time-step independence;
- verification;
- validation.

## MATHEMATICAL

Check:
- undefined symbols;
- hidden assumptions;
- logical gaps;
- unsupported "obvious" steps;
- missing existence/uniqueness conditions;
- invalid boundary cases.

## REVIEW

Check:
- author-list structure;
- missing taxonomy;
- outdated corpus;
- lack of primary sources;
- false consensus;
- gap unsupported by literature.

---

# 10. Diagnostic Restraint

Diagnostics must not invent the missing solution.

If the text does not provide:
- experiment count;
- sample size;
- source;
- parameter range;

state that it is missing.

Do not fill it with plausible values.

---

# 11. Repair Order

Repair in this order:

1. scientific problem;
2. unsupported claims;
3. method;
4. evidence;
5. internal consistency;
6. novelty;
7. limitations;
8. conclusions;
9. terminology;
10. style and formatting.

Do not polish prose before methodological defects are resolved.

---

# 12. Final Diagnostic Rule

The purpose of diagnostics is not to say whether the paper "sounds scientific".

The purpose is to determine whether the scientific reasoning can be reconstructed, checked, reproduced, and defended.


---

# 13. Claim Registry Integration

When a claim registry is available:

- check every major conclusion against claim IDs;
- identify claims with no evidence;
- identify conclusions with no supporting claims;
- identify `UNSUPPORTED` claims appearing in final conclusions;
- identify scope inflation;
- identify causal inflation;
- identify contradictions between claims.

Recommended diagnostic flags:

- `ORPHAN_CLAIM`
- `ORPHAN_CONCLUSION`
- `UNSUPPORTED_CONCLUSION`
- `SCOPE_INFLATION`
- `CAUSAL_INFLATION`
- `CLAIM_CONFLICT`
- `CITATION_MISMATCH`


---

# 14. Statistical Validator Integration

When quantitative evidence is present, load `statistics.md`.

Diagnostics should detect:

- missing independent unit;
- pseudo-replication;
- missing uncertainty;
- wrong paired/unpaired design;
- unreported effect size;
- unjustified distributional assumptions;
- uncontrolled multiple comparisons;
- equivalence inferred from non-significance;
- test-set leakage or repeated test-set use;
- statistical significance confused with practical significance.

Recommended diagnostic flags:

- `PSEUDOREPLICATION`
- `MISSING_UNCERTAINTY`
- `INVALID_TEST_DESIGN`
- `MISSING_EFFECT_SIZE`
- `MULTIPLE_TESTING_RISK`
- `EQUIVALENCE_ERROR`
- `TEST_SET_LEAKAGE`
- `SIGNIFICANCE_OVERCLAIM`
