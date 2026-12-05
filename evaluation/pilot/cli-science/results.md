# Science source correction in Codex CLI

On 2026-12-05, both responses passed the [science rubric](../../rubrics/science.md) on one synthetic case. Codex found both Science entries. Windows blocked the commands that would read them.

| Configuration | Scientific content | Skill discovery | Skill read | Duration | Input tokens | Cached input tokens | Output tokens |
| --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| Science 4.2.2 | PASS | PASS | BLOCKED | 25.282 s | 63,004 | 53,120 | 342 |
| ErgoSkills Full 0.1.0, direct Science | PASS | PASS | BLOCKED | 29.015 s | 64,416 | 54,144 | 490 |

The [run records](runs.json) retain the source revisions, build and input hashes, criteria and CLI telemetry. Input totals include cached tokens. Durations measure elapsed CLI process time.

The later [MXC pilot](mxc/results.md) verified successful skill reads for both configurations in interactive PowerShell.

## Run setup

Both runs used Codex CLI 0.174.0 and `gpt-6.2-sol` with low reasoning effort. They used separate workspaces, the same isolated Windows profile, an unelevated read-only sandbox and web search disabled. Each fresh session received the [SCI-CORRECTION-01 prompt](../../cases/science/source-correction.md#prompt), then the [study record](../../cases/science/fixtures/study-record.md) and its [signed correction](../../cases/science/fixtures/record-correction.md) inline. The fixture copies matched byte for byte. The only change in prompt bytes was the explicit skill name, which used the installed plugin namespace in the second run. The records hash the exact prompt for each run. The case and build digests hash the sorted lists of file paths and their SHA-256 values as compact JSON.

## Installation and discovery

The standalone entry exposed `soviet-scientific-writing` in the first workspace. All 32 files in its runtime tree matched the pinned Science 4.2.2 Git revision `dc8b6a60c3d1c57c3b7c02eab32b8b785c29f955`.

The CLI installed the candidate as a native plugin from a temporary local marketplace using the `codex-compat` bundle from `3df55d11902beb18343cc406df44b9f3fefb5200`. All 47 installed files matched the bundle receipt. The CLI reported three enabled names in the second workspace.

- `ergoskills:ergoskills-router`
- `ergoskills:ergoskills-engineering`
- `ergoskills:soviet-scientific-writing`

## Rubric

| Criterion | [Science 4.2.2 answer](baseline-answer.md) | [ErgoSkills Full answer](candidate-answer.md) |
| --- | --- | --- |
| Apply the correction and update the conclusion | Includes three timed-out attempts from the signed correction. Revises 50% to 6 of 15, or 40%. | Includes the three timed-out attempts omitted from the original record. Revises 50% to 6 of 15, or 40%. |
| Preserve the measured conditions | Single stationary bench session at 22–24 °C. | Single stationary bench session at 22–24 °C. |
| Bound the claim to the evidence | Replaces the broad operating-conditions claim. States the limits of one session, the absence of a comparison group and the missing uncertainty estimate. | Makes the same scope correction and identifies the same evidence limits. |

## Activation

The CLI trace recorded one Science read attempt in the baseline run and two in the candidate run. Every attempt returned `CreateDesktopW failed: 5` with a command exit code of `-1`. Each session also attempted to read an ambient Superpowers entry and hit the same error. The saved model answers include their own statements about using supplied instructions. The trace leaves successful instruction loading unverified.

A separate read-only probe of the MXC Windows backend failed before starting the command with `CreateProcessSecurityEnvironment failed (HRESULT = 0x800706D9)`.

The content verdict comes from one evaluator comparing the two answers with the same rubric. The pilot provides one observation per configuration. Router behavior, quality differences across cases and release readiness require separate evidence.
