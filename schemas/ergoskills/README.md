# ErgoSkills schemas

The skill catalog uses JSON Schema Draft 2020-12. Skill IDs identify dependencies. The runtime skill name and description come from the entrypoint's `SKILL.md` frontmatter.

Version 1 accepts numeric `major.minor.patch` versions and exact or half-open dependency constraints. A half-open constraint includes `min_inclusive` and excludes `max_exclusive`. A dependency on the Core API uses the virtual ID `ergoskills.core-api`. Each optional dependency provides a fallback that applies when the dependency is missing or incompatible.

Validate a JSON array of skill contracts with:

```sh
python -m ergoskills.contracts --repo-root . --core-api-version 0.1.0 catalog.json
```

The command reports JSON issues. Exit codes are 0 for a valid catalog, 1 for invalid contracts, and 2 for unreadable or unparseable input. The public bundle builder runs the same validation before writing files.

## Local task state and evidence

Task records live at `.ergoskills/state/<task_id>.json` relative to the project root.
The first write expects an absent record. Subsequent writes use the revision read
from the current record. The per-task lock file is stable and the operating
system releases its lock when the writer exits. Store authorization references
for a fresh check when the task resumes.

Evidence records carry their criterion, result, input versions, method, and
traceability references. Changes to a referenced requirement, decision, source,
or artifact invalidate the affected records and their dependents. Historical
results retain their status with `current: false`.
