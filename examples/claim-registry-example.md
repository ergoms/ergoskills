# Claim Registry Example

A claim registry keeps scientific conclusions traceable.

Example:

```yaml
claims:
  - id: CLM-014
    statement: "The proposed method improves macro-F1 relative to the baseline."
    type: COMPARISON
    status: SUPPORTED
    evidence_level: E4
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
