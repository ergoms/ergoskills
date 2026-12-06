# Validation Report — v4.2.2

Package at the time: `soviet-scientific-writing`

Date: 2026-09-29

Environment: Windows / Python 3.12.6

Commands and results describe the original checkout. File links point to the current locations.

## Executed checks

| Check | Observed result |
|---|---|
| `python scripts/validate_claims.py claims.yaml --schema schemas/claims.schema.json --json` | PASS: valid, 2 claims, 0 errors, 0 warnings |
| `python -m unittest discover -s tests -p "*.py" -v` | PASS: 23 test methods in 44.230 s in the pre-push rerun, including registry and package regressions |
| Bundled skill-creator `quick_validate.py`, invoked with Python UTF-8 mode against this directory | PASS: `Skill is valid!` |
| Python AST parsing of the validator and both test files | PASS: 3 files parsed |
| Manifest resource inspection | PASS: 36 references resolve; 24 module files exist |
| `git diff --check` | PASS: no whitespace errors |
| `python -m unittest discover -s tests -p test_package.py -v` after final report updates | PASS: 5 package tests in 0.056 s |
| Sequential N3 artifact size and appendix comparison | PASS: 1,511 → 1,133 word/number tokens (25.0% reduction); both appendices unchanged ignoring trailing whitespace |
| Both README repository trees | PASS: all 59 entries in each tree resolve to existing paths |
| Cumulative changed-file inventory versus Git | PASS: all 46 changed/new files are listed below; no extra inventory entries |

The publication documentation update reran the complete automated suite, the root example validator, bundled skill-format validation, and whitespace checks. It also checked both README trees and the changed-file inventory. Behavioral results below are the previously assessed v4.2.2 runs; writing tasks were not repeated for this documentation-only update.

The automated suite exercises the CLI and package interfaces, including malformed input, load failures, duplicate YAML keys, recursive merges, safe anchors/overrides, graph cycles, blocked dependencies, evidence roots, source-catalog compatibility, declared vocabularies, formal evidence, statistics warnings, and a chain of 1200 intermediate results. Subcases are grouped within unittest methods; a method count is not the number of input variants.

## Behavioral evaluation

The assessed v4.2.2 runs recorded **13 standalone cases PASS (A–M)** and **one sequential case with all three retest stages PASS (N1–N3)**. The sequential run covered a complete article, an authoritative partial source correction, and a fresh-context continuation using saved working state. The final revision retained the corrected figures, scope, definitions, negative findings and appendices while shortening the manuscript by 25.0%.

The preliminary N1 attempt exposed an oversized continuation state: 2,046 words versus 1,507 in its manuscript. The instructions and template were refined to separate compact active state from a detailed audit. In the fresh retest, state sizes were 567, 579 and 498 whitespace-delimited words across the three stages. Complete responses and artifacts were inspected against separate content-based criteria; these outcomes are not merely checks that the instructions exist.

Historical runs remain separate: A–G on v4.2.0 recorded **7 PASS**; H–K on v4.2.1 recorded **4 PASS**. See [observations and response excerpts](../tests/behavioral/RESULTS.md) and [the rubric](../tests/behavioral/README.md).

These outcomes are separate from Python test results. They demonstrate the observed behavior on the supplied cases, not a general success rate.

## Changed files and purpose

This inventory covers cumulative local changes, including the preceding 4.2.0/4.2.1 work. The 4.2.2 iteration changes writing guidance, adds the research-state template and behavioral cases, and updates integration/documentation; it does not change the validator implementation or claims schema.

| File | Purpose |
|---|---|
| [modules/concepts.md](../packages/science/modules/concepts.md) | Working distinctions, concept map, artifact development, and contribution/maturity checks. |
| [modules/materials.md](../packages/science/modules/materials.md) | Coverage/version controls, resumable research state, request closure, two-way meaning comparison, and complete deliverables. |
| [SKILL.md](../packages/science/SKILL.md) | Standard metadata and conditional routing to new checks. |
| [modules/orchestrator.md](../packages/science/modules/orchestrator.md) | Integrate coverage, concept development, applicability, request closure, and preservation into task execution. |
| [modules/core.md](../packages/science/modules/core.md) | Route substantive definitions to concept checks. |
| [modules/style.md](../packages/science/modules/style.md) | Replace synonym-only handling with meaning-aware terminology guidance. |
| [modules/diagnostics.md](../packages/science/modules/diagnostics.md) | Add unassessed/inapplicable states and prioritize substantive concept errors. |
| [modules/reviewer.md](../packages/science/modules/reviewer.md) | Anchor findings to source locations/reasons; check meaning, current-state freshness, delivery, and bounded acceptance. |
| [modules/sources.md](../packages/science/modules/sources.md) | Connect source assessment to reading coverage, inspected passages, context, and supported synthesis. |
| [modules/review.md](../packages/science/modules/review.md) | Allow source-bounded synthesis without presuming an unresolved research gap. |
| [modules/templates.md](../packages/science/modules/templates.md) | Adapt optional patterns to existing material, contribution type, and actual evidence/maturity. |
| [modules/methodological.md](../packages/science/modules/methodological.md) | Distinguish methods, applied procedures, and methodological frameworks. |
| [modules/system_design.md](../packages/science/modules/system_design.md) | Separate system, architecture, model, and component-level evidence. |
| [modules/dissertation.md](../packages/science/modules/dissertation.md) | Make requirements depend on chapter role and study type. |
| [modules/mathematical.md](../packages/science/modules/mathematical.md) | Specify non-empirical proof assessment and registry representation. |
| [modules/experimental.md](../packages/science/modules/experimental.md) | Apply reporting elements to the actual design without inventing a hypothesis for descriptive measurements. |
| [modules/ml_ds.md](../packages/science/modules/ml_ds.md) | Make empirical structure conditional on the actual task and contribution. |
| [modules/evidence.md](../packages/science/modules/evidence.md) | Distinguish proof, numerical verification, empirical validation, and content accounting. |
| [modules/claims.md](../packages/science/modules/claims.md) | Document new evidence basis, dependencies, omissions, and validator boundaries. |
| [modules/statistics.md](../packages/science/modules/statistics.md) | Clarify applicability, pending E4, dispersion versus effect uncertainty, and design-based comparison. |
| [scripts/validate_claims.py](../packages/science/scripts/validate_claims.py) | Structured errors, graph/vocabulary checks, warnings, and safe YAML loading without silent duplicate overwrites. |
| [schemas/claims.schema.json](../packages/science/schemas/claims.schema.json) | Add the non-empirical evidence-level option and optional description. |
| [claims.yaml](../packages/science/claims.yaml) | Qualify the synthetic comparison pending statistical assessment. |
| [tests/smoke_validate_claims.py](../tests/smoke_validate_claims.py) | Replace four ad-hoc assertions with discoverable CLI regressions and cleaned temporary files. |
| [tests/test_package.py](../tests/test_package.py) | Check schema, metadata, versions, and actual resource links. |
| [tests/behavioral/cases.md](../tests/behavioral/cases.md) | Raw synthetic user tasks and materials. |
| [tests/behavioral/README.md](../tests/behavioral/README.md) | Content-based rubric separated from evaluator inputs. |
| [tests/behavioral/RESULTS.md](../tests/behavioral/RESULTS.md) | Observed forward-test outcomes, excerpts, and limitations. |
| [tests/behavioral/sequential/step-1.md](../tests/behavioral/sequential/step-1.md) | Synthetic full-article revision request, source material, and initial corrections. |
| [tests/behavioral/sequential/step-2.md](../tests/behavioral/sequential/step-2.md) | Authoritative partial correction of results and tested conditions. |
| [tests/behavioral/sequential/step-3.md](../tests/behavioral/sequential/step-3.md) | Fresh-context continuation and compression with a superseded archive proposal. |
| [.github/workflows/validate-claims.yml](../.github/workflows/validate-claims.yml) | Run the entire automated suite in CI. |
| [examples/diagnostic-example.md](../packages/science/examples/diagnostic-example.md) | Expose concept drift and scope-aware assessment. |
| [examples/claim-registry-example.md](../packages/science/examples/claim-registry-example.md) | Mark fragments as illustrative and clarify evidence review/format. |
| [examples/statistical-validation-example.md](../packages/science/examples/statistical-validation-example.md) | Distinguish synthetic scientific review from executable statistics. |
| [examples/ml-paper-workflow.md](../packages/science/examples/ml-paper-workflow.md) | Add material intake, concepts, statistics, registry, and reconciliation. |
| [examples/research-state-template.md](../packages/science/examples/research-state-template.md) | Compact task-owned checkpoint for materials, concepts, meaning changes, requests, and verification boundaries. |
| [docs/ARCHITECTURE.md](ARCHITECTURE.md) | Update workflow layers, existing capabilities, and validation boundaries. |
| [docs/CLAIMS_VALIDATION.md](../packages/science/docs/CLAIMS_VALIDATION.md) | Specify CLI behavior, new checks, warnings, and compatibility. |
| [CONTRIBUTING.md](../CONTRIBUTING.md) | Document conditional module design, automated/behavioral verification, compatibility, and release documentation. |
| [README.md](../README.md) | Document 4.2 capabilities, applicability, and test commands in English. |
| [README_RU.md](../README_RU.md) | Synchronize the Russian feature and verification description. |
| [manifest.json](../packages/science/manifest.json) | Register new resources and version 4.2.2. |
| [VERSION](../packages/science/VERSION) | Set package version to 4.2.2. |
| [CHANGELOG.md](../CHANGELOG.md) | Record changes and intentional validation tightening. |
| [VALIDATION_REPORT.md](VALIDATION_REPORT.md) | Record actual verification and this change inventory. |

## Limits and compatibility

- This report records local checks before publication. At that point, a hosted GitHub Actions run for these changes had not been triggered or observed; its commands were exercised locally. Subsequent hosted runs have their own GitHub Actions records.
- Behavioral cases use synthetic text, including explicitly unavailable content. The sequential fixture includes a complete article and appendices; it does not represent a genuinely large corpus. Real papers, large-context retention, PDF/OCR extraction, repeated-run variability, and cross-product installation were not tested.
- The statistical case checks interpretation, not an independent calculation from raw data. The sequential task uses text inputs and saved state, not actual platform compaction or PDF/OCR extraction.
- Valid legacy field shapes and E0–E5 remain supported. Previously accepted cycles, unsupported dependencies, and unrooted claims can now fail intentionally. New `NOT_APPLICABLE` records require the updated schema and validator together.
- Uncataloged external sources are accepted with warnings for compatibility. The validator does not fetch sources, prove theorems, verify measurements, or establish corpus completeness.
- Duplicate explicit YAML keys and recursive YAML merges now fail as loading errors with exit code 2; valid anchors and merge overrides remain supported. No schema or CLI contract was changed in 4.2.1.
- Version 4.2.2 adds an optional Markdown working state and scientific meaning-review procedure; it does not implement automatic semantic equivalence checking or change the registry/CLI contract.
- No new runtime dependencies were introduced. Requirements and unrelated domain modules were left unchanged.
