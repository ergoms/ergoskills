# ML Paper Workflow Example

Recommended module set:

```text
orchestrator
+ core
+ style
+ evidence
+ ml_ds
+ experimental
+ sources
+ diagnostics
+ reviewer
```

## Stage 1 — Problem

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

The reviewer should challenge:

- whether the baseline is fair;
- whether the dataset supports generalization;
- whether the improvement is statistically meaningful;
- whether limitations are explicit.
