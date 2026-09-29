# Claim Registry Example

A claim registry keeps scientific conclusions traceable.

Synthetic illustrative fragment, not a complete standalone registry. Use the root `claims.yaml` for all required fields and declared entities. Assume the statistical assessment below was completed for this hypothetical example; do not copy that status into unreviewed work.

```yaml
claims:
  - id: CLM-014
    statement: "The proposed method improves macro-F1 relative to the baseline."
    type: COMPARISON
    status: SUPPORTED
    evidence_level: E4
    statistical_validation:
      status: VALIDATED
      issues: []
    evidence:
      - EXP-03
      - TAB-04
    limitations:
      - "Only Dataset A was evaluated."
    supports:
      - CONCLUSION-02
    allowed_in_conclusions: true
```

The key distinction is that the registry stores not only the sentence, but also:

- what kind of claim it is;
- what evidence supports it;
- how strong that evidence is;
- the scope in which the statement is valid;
- which conclusion depends on it.

An unsupported generalization may look like this:

```yaml
- id: CLM-015
  statement: "The method generalizes to other datasets."
  type: GENERALIZATION
  status: UNSUPPORTED
  evidence_level: E0
  evidence: []
  allowed_in_conclusions: false
```

This prevents the final manuscript from turning a local result into a universal conclusion.

For a formal result, `evidence_level: NOT_APPLICABLE` requires a reason in `notes` and a proof/source reference when supported or allowed in conclusions. This means the empirical scale is inapplicable, not that evidence is unnecessary. The root example uses `PARTIALLY_SUPPORTED` / E3 because its statistical review is pending.
