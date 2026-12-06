# Diagnostic Example

Synthetic input (the inspected scope is only this excerpt):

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

### Concept identity — MAJOR

The passage changes from a model to an architecture without defining their relationship or an architectural contribution. Inspect the actual model, method, and system description using `concepts.md`; do not rename all three to one word. The reported model metric cannot alone establish architecture-wide superiority. These descriptions are not available in the excerpt, not necessarily absent from an unseen full paper.

### 2. Metric interpretation — MAJOR

**Problem:** Only accuracy is reported.

**Why it matters:** Accuracy may be misleading under class imbalance.

**What to fix:** Report class distribution and justify the metric. Add macro-F1, balanced accuracy, or another appropriate metric if needed.

### 3. Reproducibility — MAJOR

Not provided in the inspected excerpt; assessment of an unseen full paper remains `NOT_ASSESSED`:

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

A bounded descriptive revision is possible now: «В предоставленном фрагменте сообщается accuracy 92 % на собственном наборе данных; сравнительное превосходство и архитектурный вклад по этим сведениям не установлены». Record weakening of the original conclusion as a substantive correction. Strong comparative conclusions require the missing evidence. A full-paper task also requires the material/concept maps and content reconciliation from `materials.md`.
