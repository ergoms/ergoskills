# Statistical Claim Validation Example

All values in this example are synthetic. The assessments below are scientific review examples, not statistical computations performed by the Python registry validator. Repeated runs strengthen the available evidence only to the extent supported by the design and analysis.

Suppose a manuscript contains the claim:

> The proposed model significantly outperforms the baseline.

A weak evidence block:

```yaml
runs: 1
baseline_macro_f1: 0.801
proposed_macro_f1: 0.842
```

This is not enough to justify a strong stability claim.

The validator may produce:

```yaml
claim_id: CLM-001
statistical_validation:
  status: PARTIAL
  issues:
    - "Only one run is reported."
    - "Run-to-run variance is unknown."
    - "No confidence interval is available."
```

The claim may remain a descriptive result:

> On the reported run, the proposed model achieved macro-F1 = 0.842 compared with 0.801 for the baseline.

But not:

> The proposed model reliably outperforms the baseline.

After repeated runs:

```yaml
runs: 5
baseline_macro_f1_mean: 0.801
baseline_macro_f1_sd: 0.005
proposed_macro_f1_mean: 0.842
proposed_macro_f1_sd: 0.006
```

the evidence becomes stronger, but the validator should still check:

- identical evaluation protocol;
- test-set reuse;
- paired comparison;
- appropriate uncertainty;
- whether the observed difference is practically meaningful.
