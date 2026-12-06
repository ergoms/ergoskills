# Contributing

Contributions should strengthen scientific rigor rather than add stylistic complexity.

## Good contributions

Examples:

- new domain modules;
- stronger reproducibility checks;
- statistical diagnostics;
- source-verification workflows;
- dissertation consistency rules;
- terminology and notation control;
- scientific visualization rules;
- proof and dimensional-consistency checks.

## Design requirements

A new rule should answer at least one of these questions:

- What scientific error does this prevent?
- What ambiguity does this remove?
- What evidence requirement does this enforce?
- What part of the research workflow does this improve?

Avoid additions whose only purpose is to make prose sound more academic.

## Adding a module

A domain module should normally contain:

1. trigger conditions;
2. recommended structure;
3. mandatory checks;
4. evidence requirements;
5. failure modes;
6. quality-control rules.

State when each requirement applies. A review chapter need not contribute a new method, and a formal proof need not have empirical statistics. Preserve the author's justified terminology and disciplinary definitions; use [concept checks](packages/science/modules/concepts.md) for substantive ambiguity rather than global synonym replacement.

Reuse [materials and preservation rules](packages/science/modules/materials.md) for reading coverage, version priority, prior corrections, and content reconciliation. Extend the relevant module instead of duplicating a conflicting checklist. Keep the [Science entrypoint](packages/science/SKILL.md) focused on routing to its modules. Register new runtime resources in the [Science manifest](packages/science/manifest.json) and [bundle allowlist](packages/science/runtime-files.json) as applicable.

## Verification

Run from the repository root with the current Python interpreter:

```bash
python -m pip install -r requirements.txt
python packages/science/scripts/validate_claims.py packages/science/claims.yaml --schema packages/science/schemas/claims.schema.json --json
python -m unittest discover -s tests -p "*.py" -v
git diff --check
```

The workflow in [.github/workflows/validate-claims.yml](.github/workflows/validate-claims.yml) runs the validator and complete automated suite. Package tests check the schema, local Markdown links, manifest resources, version agreement and entry-point metadata. Use the standard library's `unittest`, `sys.executable` for subprocess tests, and automatically cleaned temporary files. No additional test framework is required.

Preserve the validator's CLI flags, JSON keys and exit codes `0/1/2` unless a separately documented interface change is intended. Add regressions for changed behavior and malformed input; `--json` failures must remain parseable. See the [validation contract](packages/science/docs/CLAIMS_VALIDATION.md).

### Writing behavior

Instruction presence and passing registry tests do not establish scientific quality. For changes to writing behavior, add or reuse raw tasks in [tests/behavioral/cases.md](tests/behavioral/cases.md) and keep assessment criteria in the separate [rubric](tests/behavioral/README.md).

Give the performer the skill and raw inputs without the rubric, intended answer, or earlier findings. Assess the actual output for discovered problems, scientific meaning, source coverage, and delivery of the requested text. For continuation changes, use the staged source-update/resumption task as documented in the rubric. Record observed failures as well as successful retests in [RESULTS.md](tests/behavioral/RESULTS.md); identify synthetic inputs, unavailable content, run context and checks that were not performed. Inspect temporary artifacts before cleaning them.

## Release documentation

Keep [README.md](README.md), [README_RU.md](README_RU.md), architecture and validator documentation consistent with implemented behavior. Record changes and compatibility in [CHANGELOG.md](CHANGELOG.md), and actual commands, outcomes and limitations in [VALIDATION_REPORT.md](docs/VALIDATION_REPORT.md). Do not relabel historical runs as new-version verification or claim hosted CI success from a local run.

For a Science version change, update `VERSION`, `manifest.json` and the `SKILL.md` title in `packages/science/` together with the English and Russian scientific writing guides. The optional task-owned `research-state.md` is user work, not a new required registry field or a generated file to commit into the skill package.

## Style

The project should remain:

- modular;
- tool-agnostic;
- evidence-driven;
- concise where possible;
- explicit about missing information.

## Pull requests

A useful pull request should explain:

- what problem is being addressed;
- which module is affected;
- why the change improves scientific reliability;
- whether existing workflows change.
