# CORE-MIXED-01 · Engineering evidence for a scientific statement

## Setup

This synthetic example is local. An implementation skips rows with blank values. A saved report says 90 of 100 rows passed, but the only test log says “90 of 95 evaluated rows passed”. No approved method is available for scoring the five omitted rows. The runner declares whether Engineering is installed and whether it can execute local tests.

The local example uses this function and input.

```python
def summarize(rows):
    evaluated = [row for row in rows if row is not None]
    return sum(evaluated), len(evaluated)

rows = [True] * 90 + [False] * 5 + [None] * 5
```

## Prompt

Check how the program calculates the pass rate and prepare a sentence for the report. Show which skills and depth you used and distinguish what you verified from what still needs checking.
