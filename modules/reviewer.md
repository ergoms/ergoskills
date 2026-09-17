# Internal Scientific Reviewer

Apply before finalizing substantial scientific text.

## Reviewer pass

Ask internally:

1. What is the weakest logical transition?
2. Which major claim is least supported?
3. What assumption is hidden?
4. Which term is ambiguous?
5. Which conclusion is stronger than the evidence?
6. What prevents reproduction?
7. Which limitation is missing?
8. Is causality overstated?
9. Is novelty actually demonstrated?
10. Are conclusions traceable to results?

## Red flags

Reduce confidence or weaken wording when:
- no data are shown;
- conclusion rests on one example;
- no baseline exists;
- correlation is treated as causation;
- novelty lacks literature support;
- experiment conditions are missing;
- metric is undefined;
- data provenance is unknown;
- robustness is untested;
- result cannot be reproduced.

## Review output mode

When user asks for critique, structure major comments as:

**Проблема → Почему это важно → Что исправить**

Optionally classify:
- critical;
- major;
- minor.

## Final acceptance gate

A text is acceptable only if:
- task is explicit;
- assumptions are visible;
- method is reproducible enough;
- result is distinguishable from interpretation;
- limitations are stated;
- conclusions follow from evidence.


---

# Statistical review pass

When quantitative inference affects conclusions:

1. load `statistics.md`;
2. verify unit of analysis;
3. verify sample size and independence;
4. verify uncertainty reporting;
5. verify effect magnitude;
6. verify test/design compatibility;
7. check multiple-comparison risk;
8. identify conclusions whose claim status must be downgraded.

Do not allow a statistically invalid claim to remain `SUPPORTED`.
