# ML Paper Workflow Example

Recommended module set:

```text
orchestrator
+ materials (when supplied material is used)
+ concepts (when formulating or checking the contribution)
+ core
+ style
+ evidence
+ ml_ds
+ experimental
+ sources
+ diagnostics
+ statistics
+ claims (when traceability is activated)
+ reviewer
```

## Stage 1 — Problem

For revision, first inventory/read the agreed material using `materials.md`, establish contribution identity, and diagnose the existing draft before rewriting. The stages below organize a new study; late diagnostics do not replace pre-revision diagnosis.

Define:

- prediction or classification task;
- input;
- output;
- evaluation criterion;
- practical or theoretical constraint.

## Stage 2 — Dataset

Record:

- source;
- size;
- class distribution;
- inclusion/exclusion criteria;
- preprocessing;
- leakage risks.

## Stage 3 — Baselines

Select baselines that represent:

- simple reference;
- established method;
- closest competing approach.

## Stage 4 — Experimental protocol

Record:

- split;
- seed;
- number of runs;
- hyperparameters;
- hardware/software;
- stopping criterion.

## Stage 5 — Results

Report:

- primary metric;
- baseline comparison;
- mean;
- standard deviation or confidence interval;
- secondary metrics.

## Stage 6 — Analysis

Add:

- ablation study;
- error analysis;
- failure cases;
- class-wise analysis where relevant.

## Stage 7 — Diagnostics

Check:

- leakage;
- unsupported novelty;
- missing reproducibility;
- overclaiming;
- mismatch between metric and conclusion.

## Stage 8 — Reviewer

Before review, reconcile significant original content with the revision and validate any active claim registry. Report coverage and substantive changes according to task scale.

The reviewer should challenge:

- whether the baseline is fair;
- whether the dataset supports generalization;
- whether the improvement is statistically meaningful;
- whether limitations are explicit.
