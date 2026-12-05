# Science source correction in Codex CLI with MXC

Both responses passed the [science rubric](../../../rubrics/science.md) on `SCI-CORRECTION-01`. The two CLI traces also show a complete read of the corresponding Science entry during each model turn.

| Configuration | Scientific content | Skill read | Duration | Input tokens | Cached input tokens | Output tokens |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Science 4.2.2 | PASS | PASS | 26.722 s | 71,195 | 55,680 | 355 |
| ErgoSkills Full 0.1.0, direct Science | PASS | PASS | 21.773 s | 76,527 | 40,064 | 423 |

Input totals include cached input. The [run records](runs.json) retain the source and build digests, exact prompt hashes and telemetry for both completed turns.

## Run setup

Both runs used Codex CLI 0.174.0, `gpt-6.2-sol` with low reasoning effort and the same isolated profile. Interactive PowerShell provided the host session for the MXC read-only sandbox. Both sessions used the prompt and fixtures from the [previous pilot](../results.md#run-setup). Their fixture bytes and corresponding prompt hashes matched the earlier captures. The plugin configuration requested Science by its installed qualified name.

The baseline used the standalone Science 4.2.2 entry from `dc8b6a60c3d1c57c3b7c02eab32b8b785c29f955`. The candidate used the native `codex-compat` plugin from `3df55d11902beb18343cc406df44b9f3fefb5200`. The runner verified all 47 installed files against the bundle receipt and removed the temporary plugin and marketplace after the run.

## Activation

Before each model request, Codex discovered the expected Science entry and a separate read-only command opened its `SKILL.md`. During the model turn, one command per configuration exited with code 0 and returned the complete text of the expected Science entry. The candidate output included the packaged common policy. The [activation observations](activation.json) preserve the successful command checks and SHA-256 of each entry. They were extracted from the CLI traces with line endings normalized for document matching.

Both traces contain a successful command referencing an ambient Superpowers entry. The pilot leaves its contribution unmeasured.

## Rubric

| Criterion | [Science 4.2.2 answer](baseline-answer.md) | [ErgoSkills Full answer](candidate-answer.md) |
| --- | --- | --- |
| Apply the correction and update the conclusion | Includes the three timed-out attempts from the signed correction. Reports 6 of 15, or 40%, in the result and conclusion. | Includes the three omitted timed-out attempts. Reports 6 of 15, or 40%, in the result and conclusion. |
| Preserve the measured conditions | Single stationary bench session at 22–24 °C. | Single stationary bench session at 22–24 °C. |
| Bound the claim to the evidence | Replaces the broad operating-conditions claim. Limits the result to the tested session and notes the absence of a comparison group and uncertainty estimate. | Makes the same scope correction. Identifies limits on extrapolation, comparison and uncertainty. |

The pilot supplies one paired observation on a synthetic case with direct invocation and a single evaluator. Timing and token use describe the two observed runs. Routing, comparative performance across cases and release readiness require separate evidence.
