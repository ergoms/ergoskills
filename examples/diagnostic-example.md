# Diagnostic Example

Input:

> We propose a new model that significantly improves classification quality.
> The model was tested on our dataset and achieved 92% accuracy.
> Therefore, the proposed architecture is more effective than existing solutions.

Diagnostic output:

## Общая оценка состояния

The text contains a result claim, but the evidence is insufficient for the stated conclusion.

## Критические проблемы

### 1. Unsupported comparative conclusion — CRITICAL

**Problem:** The text states that the architecture is more effective than existing solutions.

**Why it matters:** No baseline or external comparison is reported.

**What to fix:** Add at least one relevant baseline evaluated under the same protocol.

## Существенные проблемы

### 2. Metric interpretation — MAJOR

**Problem:** Only accuracy is reported.

**Why it matters:** Accuracy may be misleading under class imbalance.

**What to fix:** Report class distribution and justify the metric. Add macro-F1, balanced accuracy, or another appropriate metric if needed.

### 3. Reproducibility — MAJOR

Missing:

- dataset size;
- split strategy;
- random seed;
- number of runs;
- variance;
- preprocessing;
- model configuration.

## Recommended repair order

1. Define the evaluation protocol.
2. Add baseline methods.
3. Report dataset properties.
4. Repeat evaluation across multiple runs.
5. Add uncertainty.
6. Reconsider the strength of the conclusion.

Revised conclusion should only be written after these defects are resolved.
