# Changelog

## Unreleased

- Rename the active scientific skill to ErgoSkills Science (`ergoskills-science`) and consolidate its source and resources in `packages/science/`.
- Update routing and package discovery to use the new entry. Preserve the Science contract ID, claim schema ID, and package-relative validator interface.

## v4.2.2

### Changed

- Align experimental, mathematical, ML, dissertation, diagnostic, style, and review guidance with task applicability and content preservation. Do not require invented hypotheses/corollaries/gaps, discard essential unreferenced equations, or block independent local editing on unresolved research questions.
- Add a compact working research-state template and resumption procedure with source/output identity, partial version priority, accepted decisions, request closure, and invalidation of affected checks.
- Compare original and revised meaning in both directions, including polarity, quantifiers, scope, support, maturity, attribution, unsupported additions, and unjustified weakening.
- Anchor reviewer findings to actual passages, grounds, consequences, and repairs; distinguish errors, unassessed points, and optional improvements.
- Synchronize both README file trees, applicability guidance, installation/continuation examples and observed verification results. Document automated and behavioral checks for contributors, and clarify the separate roles of research state and claim validation.
- Correct the illustrative paired-comparison example: 0.842 − 0.801 = 0.041; distinguish the standard deviation of paired differences from uncertainty of their mean.

### Verification

- Add local-edit and mathematical meaning-review cases, plus a three-turn article revision with a partial source correction and fresh-context resumption.
- Record current-version regression and sequential-run outcomes separately from the historical v4.2.0/v4.2.1 runs in `tests/behavioral/RESULTS.md` and [the validation report](docs/VALIDATION_REPORT.md).
- The first sequential attempt exposed an oversized state; separate active state from exhaustive reconciliation and verify the compact version in a fresh three-stage retest. The recorded evaluation passed 13 standalone cases and all three retest stages, within the reported synthetic-input limits.

### Compatibility

The working state is optional task output, not a new required registry. Claims schema, validator CLI/report contract, Python dependencies, and module architecture remain unchanged.

## v4.2.1

### Changed

- Develop the scientific content of each contribution type, including inputs, operations, relations, assumptions, and the distinction between specification, implementation, and validation.
- Carry forward accepted corrections and propagate substantive changes through the agreed manuscript; return the requested complete text alongside bounded reporting.
- Preserve numerical context and citation support at inspected source locations. Templates and reviews no longer presume a research gap or novelty.
- Statistical review distinguishes observation dispersion from uncertainty of the comparative effect; run count or a smaller effect than raw standard deviation alone does not invalidate a result.
- Reject duplicate explicit YAML keys and recursive YAML merges with structured loading errors. Safe anchors and explicit merge overrides remain supported.

### Verification

- Add CLI regressions for ambiguous mappings and preserved merge values/precedence.
- Add four synthetic forward tasks covering contribution development, distributed corrections, source-bounded review synthesis, and paired comparisons. Actual run results are recorded in [the validation report](docs/VALIDATION_REPORT.md) and `tests/behavioral/RESULTS.md`.

### Compatibility

No schema fields, CLI/report contracts, runtime dependencies, or module architecture changed. Ambiguous duplicate-key YAML files that previously lost values silently now fail with exit code 2.

## v4.2.0

### Added

- Working distinctions and contribution checks for scientific concepts, with a context-aware concept map.
- Supplied-material inventory, reading coverage, version reconciliation, and content preservation checks.
- Scope-dependent reporting and diagnostic statuses `NOT_ASSESSED` / `NOT_APPLICABLE`.
- Non-empirical `evidence_level: NOT_APPLICABLE`, with a required explanation in existing `notes` and an optional dictionary description.
- Iterative cycle, evidence-root, and transitive blocked-dependency checks; declared-vocabulary validation.
- Registry and package regression tests in CI, plus separate synthetic behavioral tasks and evaluation criteria.
- Skill discovery frontmatter using the existing package name.

### Changed

- Structural validation finishes before semantic processing; loading/structure errors produce the normal report, including JSON when requested.
- Conclusion-eligible partial claims require evidence/sources. Tasks, conclusions, empty result chains, and dependencies alone cannot supply evidence roots.
- External references without a non-empty source catalog retain compatibility but produce warnings; E4 with unfinished/absent statistical review also warns.
- Research requirements depend on study type and chapter role; mathematical proofs are not ranked by empirical repetition.
- The synthetic example now uses a qualified partial comparison while statistical review is pending.
- Documentation distinguishes executable checks from scientific review and records actual test outcomes.

### Compatibility

CLI options, report keys, exit codes, existing E0–E5 values, and registry version 1 remain supported. No dependencies or universally required fields were added. Previously accepted cyclic, unrooted, or blocked-dependent registries can now fail intentionally. Older validators do not understand `NOT_APPLICABLE`; update the schema and validator together. Natural-language `validation_rules` remain documentation rather than executable rules.

## v4.1

### Added

- JSON Schema for `claims.yaml`;
- semantic claim-registry validator;
- required-field and allowed-value validation;
- global ID uniqueness checks;
- evidence and dependency reference checks;
- hard prohibition of unsupported claims in conclusions;
- orphan-conclusion detection;
- statistical-status conflict checks;
- validation documentation and CI-ready exit codes.

## v4

### Added

- statistical validation module;
- claim-level statistical validation state;
- pseudo-replication and uncertainty checks;
- effect-size and multiple-comparison checks;
- ML run-variability and test-set leakage checks;
- automatic claim downgrade rules when statistical support fails;
- statistical review integration with diagnostics and reviewer.

## v3.1

### Added

- claim registry module;
- YAML-based scientific claim traceability;
- claim-to-evidence and claim-to-conclusion mapping;
- scope and causality inflation checks;
- orchestrator integration for high-rigor work.

## v3

### Added

- research orchestrator;
- diagnostic-first revision mode;
- research maturity classification;
- evidence-status classification;
- dissertation consistency diagnostics;
- evidence-strength calibration;
- module routing patterns.

### Changed

- `SKILL.md` now acts as a lightweight router;
- existing-paper workflows now diagnose before rewriting;
- substantial outputs require a reviewer pass.

## v2

### Added

- domain-specific research modes;
- four rigor levels;
- ML/DS reproducibility checks;
- computational verification/validation distinction;
- stronger novelty and limitation rules.

## v1

### Added

- core Soviet scientific-writing methodology;
- problem formulation;
- assumptions;
- evidence discipline;
- figures/tables/formulas rules;
- experimental description;
- conclusions and applicability limits.
