# claims.yaml Validation

The Claim Registry uses two validation layers.

## 1. Structural validation

File:

`schemas/claims.schema.json`

The JSON Schema validates:

- mandatory top-level fields;
- mandatory claim fields;
- accepted claim types;
- accepted claim statuses;
- evidence levels E0–E5;
- statistical validation statuses;
- ID syntax;
- basic entity structures;
- boolean `allowed_in_conclusions`;
- expected list/object types.

A claim must contain at least:

```yaml
id:
statement:
type:
status:
evidence_level:
evidence:
sources:
scope:
limitations:
manuscript_locations:
supports:
depends_on:
allowed_in_conclusions:
```

## 2. Semantic validation

File:

`scripts/validate_claims.py`

Run:

```bash
python scripts/validate_claims.py claims.yaml \
  --schema schemas/claims.schema.json
```

The semantic validator checks:

### ID uniqueness

Every entity and claim ID must be unique.

### Evidence references

Every ID in:

- `claim.evidence`
- `result.evidence`
- `claim.depends_on`

must resolve to a declared registry object where applicable.

Typed fields are stricter:

- `task_ids` → `entities.tasks`
- `result_ids` → `entities.results`
- `novelty_ids` → `entities.novelty`
- `defended_proposition_ids` → `entities.defended_propositions`

### Conclusion safety

Claims with status:

- `UNSUPPORTED`
- `CONFLICTING`
- `PENDING_VERIFICATION`

must satisfy:

```yaml
allowed_in_conclusions: false
```

and must not reference a conclusion ID through `supports`.

Claims marked `PARTIALLY_SUPPORTED` may be used only with qualified wording and should contain explicit limitations.

### Supported claims require support

A `SUPPORTED` claim must reference at least one item through:

- `evidence`, or
- `sources`.

### Orphan conclusions

Every declared conclusion must have at least one eligible supporting claim:

- status `SUPPORTED` or `PARTIALLY_SUPPORTED`;
- `allowed_in_conclusions: true`;
- conclusion ID present in that claim's `supports`.

### Statistical conflicts

A claim cannot remain `SUPPORTED` and conclusion-eligible when:

```yaml
statistical_validation:
  status: INVALID
```

## Exit codes

- `0` — valid;
- `1` — validation errors;
- `2` — loading/parsing failure.

## CI usage

The validator can be used as a repository quality gate:

```bash
python scripts/validate_claims.py claims.yaml \
  --schema schemas/claims.schema.json
```

A non-zero exit code should fail the CI job.

## Design principle

JSON Schema validates form.

The Python validator validates scientific registry logic.

Both layers are required because cross-reference integrity and conclusion eligibility cannot be expressed cleanly through JSON Schema alone.
