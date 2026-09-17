# Research Orchestrator

This module coordinates the entire scientific-writing workflow.

Its purpose is to decide:

- what kind of research task is being performed;
- which domain modules are needed;
- which execution mode should be used;
- whether diagnostics should precede drafting;
- which rigor level is appropriate;
- which validation and reviewer passes are required.

The orchestrator should reduce unnecessary rule loading while increasing consistency.

---

# 1. Input Classification

Before writing, classify the request across five dimensions.

## A. Execution mode

Choose one or more:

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

## B. Research mode

Choose one or more:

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

## C. Rigor level

- LEVEL 1 — academic
- LEVEL 2 — research
- LEVEL 3 — dissertation
- LEVEL 4 — fundamental

## D. Evidence status

Classify available evidence:

- COMPLETE — sufficient for supported drafting;
- PARTIAL — some claims are supported, but gaps remain;
- STRUCTURAL — only outline/notes exist;
- ABSENT — no evidence supplied;
- CONFLICTING — sources/results disagree.

## E. Task maturity

Determine current research stage:

1. idea;
2. problem formulation;
3. hypothesis;
4. literature review;
5. methodology;
6. experiment;
7. analysis;
8. manuscript;
9. revision;
10. finalization.

---

# 2. Default Decisions

If the user provides a finished or partially finished scientific text and asks to improve it:

- use DIAGNOSE first;
- then choose REWRITE, HARDEN, NORMALIZE, or REVIEW_CHECK.

If the user provides only a topic:

- do not jump directly to a complete article;
- first establish problem, object, subject, goal, tasks, and evidence needs.

If the user provides experimental results:

- prioritize evidence, experimental, statistics, and reviewer modules.

If the user asks for dissertation-grade text:

- use LEVEL 3;
- load dissertation, sources, diagnostics, reviewer.

If the task contains ML/AI experimentation:

- combine `ML_DS + EXPERIMENTAL`;
- add sources and reviewer;
- use diagnostics before revision if an existing draft is supplied.

---

# 3. Module Loading Logic

Always load conceptually:

- `core.md`
- `style.md`
- `evidence.md`

Then load one or more research modules.

For source-based work:
- `sources.md`

For substantial text:
- `reviewer.md`

For pre-revision analysis:
- `diagnostics.md`

For reusable section generation:
- `templates.md`

---

# 4. Orchestration Patterns

## Pattern A — New research article

1. classify research mode;
2. determine rigor;
3. identify current maturity stage;
4. establish research problem;
5. load domain module;
6. define evidence requirements;
7. draft structure;
8. write section by section;
9. apply reviewer pass;
10. finalize conclusions.

## Pattern B — Existing paper revision

1. run DIAGNOSE;
2. identify critical defects;
3. classify defects:
   - logic;
   - evidence;
   - terminology;
   - methodology;
   - statistics;
   - structure;
   - novelty;
4. select repair modules;
5. perform HARDEN / REWRITE / NORMALIZE;
6. run reviewer;
7. rerun short diagnostics;
8. finalize.

## Pattern C — Dissertation chapter

1. determine chapter role in dissertation;
2. check relation to goal/tasks;
3. run diagnostics if text exists;
4. load `dissertation.md`;
5. load subject module;
6. verify novelty/result contribution;
7. verify local chapter conclusion;
8. ensure bridge to next chapter;
9. reviewer pass.

## Pattern D — Literature review

1. load `review.md`;
2. load `sources.md`;
3. classify source corpus;
4. group by approach rather than author;
5. identify contradictions;
6. formulate research gap;
7. check whether gap actually follows from literature.

## Pattern E — ML / Data Science paper

1. load `ml_ds.md`;
2. load `experimental.md`;
3. load `sources.md`;
4. verify dataset provenance;
5. inspect split and leakage;
6. inspect baselines;
7. inspect metrics;
8. inspect uncertainty / repeated runs;
9. inspect ablation and error analysis;
10. reviewer pass.

---

# 5. Escalation Rules

Escalate rigor when:

- publication venue is peer-reviewed;
- dissertation context is present;
- causal claims are made;
- new method/novelty is claimed;
- safety-critical engineering is involved;
- statistical inference drives conclusions.

Escalation means adding:

- stronger evidence checks;
- more explicit assumptions;
- reproducibility;
- quantitative uncertainty;
- alternative explanations;
- stronger reviewer pass.

---

# 6. Stop Conditions

Do not continue to strong scientific conclusions when:

- source data are absent;
- claimed experiment is undocumented;
- key metric is undefined;
- novelty depends on unverified literature;
- causal wording lacks causal design;
- central variables are undefined.

Instead state the exact missing element.

---

# 7. Output Strategy

When DIAGNOSE is active:

1. do not immediately rewrite;
2. first produce the diagnostic map;
3. rank defects by severity;
4. identify missing evidence;
5. recommend repair order.

When WRITE is active:

1. draft only from known evidence;
2. mark missing inputs;
3. avoid fabricated completeness.

When REVIEW_CHECK is active:

1. behave as a skeptical scientific reviewer;
2. identify fatal and major methodological issues before stylistic ones.

---

# 8. Orchestrator Decision Matrix

| Situation | Execution | Research modules | Extra modules |
|---|---|---|---|
| Existing ML article | DIAGNOSE + HARDEN | ML_DS + EXPERIMENTAL | SOURCES + REVIEWER |
| Engineering report | WRITE/REWRITE | ENGINEERING | EVIDENCE + REVIEWER |
| Dissertation chapter | DIAGNOSE + REWRITE | DISSERTATION + domain | SOURCES + REVIEWER |
| Literature review | WRITE/CRITIQUE | REVIEW | SOURCES |
| Mathematical proof | WRITE/CRITIQUE | MATHEMATICAL | REVIEWER |
| Numerical simulation | WRITE/HARDEN | COMPUTATIONAL | EXPERIMENTAL + REVIEWER |
| Student thesis | STRUCTURE/WRITE | EDUCATIONAL + domain | SOURCES |
| System architecture study | WRITE/HARDEN | SYSTEM_DESIGN | EVIDENCE + REVIEWER |

---

# 9. Final Orchestrator Audit

Before final output ask:

- Was the correct research mode selected?
- Were unnecessary modules avoided?
- Were missing facts left explicit rather than invented?
- Was diagnostics used where revision required diagnosis?
- Was the reviewer pass applied to substantial claims?
- Are conclusions proportional to evidence?


---

# 10. Claim Registry Activation

Load `claims.md` when one or more of the following applies:

- rigor level is LEVEL 3 or LEVEL 4;
- novelty is claimed;
- causal claims are present;
- the manuscript contains many quantitative conclusions;
- dissertation consistency is being checked;
- the user requests traceability;
- peer-review preparation is requested.

Use `claims.yaml` as the recommended persistent registry format.

For short texts, claim tracking may remain internal.

Before finalization:

1. verify that major conclusions map to supported claims;
2. verify that supported claims map to evidence or sources;
3. prohibit unsupported claims from entering conclusions;
4. check claim scope against actual evidence.


---

# 11. Statistical Validator Activation

Load `statistics.md` when:

- quantitative experimental comparisons are present;
- repeated runs or measurements are used;
- statistical significance is claimed;
- confidence intervals or uncertainty estimates are required;
- correlations or regressions affect conclusions;
- ML/DS models are quantitatively compared;
- dissertation-grade quantitative evidence is being reviewed;
- claim status depends on statistical support.

Recommended order:

```text
evidence
→ statistics
→ claims
→ reviewer
```

If statistical validation materially fails, downgrade affected claims before finalizing conclusions.


---

# 12. Claim Registry Validation Gate

If `claims.yaml` is active:

1. validate structure with `schemas/claims.schema.json`;
2. run `scripts/validate_claims.py`;
3. repair broken references and status conflicts;
4. block unsupported claims from conclusions;
5. only then proceed to reviewer-pass.

A registry with validation errors is not considered ready for final scientific output.
