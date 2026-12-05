# ErgoSkills candidate evaluation

## Release decision

Build `a5f48cb` passed the candidate threshold. All six candidate artifacts passed their mandatory criteria. The candidate won two of three engineering pairs and tied the third. All scientific pairs tied. These results qualify the build for the `v0.1.0-candidate.1` prerelease under the candidate protocol.

## Matched work samples

The engineering sample was adapted from a completed Chromium test repair. The scientific sample was adapted from a completed technical-report revision. Each pair received the same sanitized inputs, prompt, read-only MXC capabilities, Codex CLI 0.174.0, model (`gpt-6.2-sol`) and low reasoning effort. An evaluator scored the final artifacts without arm labels. No Superpowers resource reads were observed in the measured comparison series. An earlier exploratory series was excluded because Superpowers resources were read in both arms.

### Diagnostic series on `0f2c050`

| Work sample | Candidate wins | Stock wins | Ties | Candidate mandatory passes | Median time, candidate / stock | Median output tokens, candidate / stock |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Chromium test repair | 1 | 1 | 1 | 3/3 | 42.765 s / 35.780 s | 1,258 / 1,043 |
| Scientific table revision | 1 | 0 | 2 | 3/3 | 27.337 s / 23.713 s | 917 / 685 |

In the engineering sample, a stock answer won one pair by preserving coverage of the browser event handler. A candidate answer won another pair because the stock patch was malformed. Five of six proposed patches passed `git apply --check` against the extracted file. The engineering result is diagnostic only. Anonymizing asset names inadvertently changed their expected sort order. That error was corrected before the final engineering comparison.

In the scientific sample, both arms separated incompatible measurement bases and preserved the supplied experimental limits. The candidate won one pair by identifying an additional limit on interpreting a reported test rate. The higher observed median time and output counts do not establish a general cost difference. This comparison used two adapted tasks, three pairs per task, and one blinded evaluator. The work samples, individual outputs, and raw traces remain local.

### Scientific result on `a5f48cb`

All three scientific pairs tied, and all candidate answers passed the mandatory checks. Median duration was 43.408 s for the candidate and 23.531 s for stock Codex. Median output length was 912 and 664 tokens, respectively. All answers preserved the mass basis of each energy-density result, kept the two cycling experiments distinct, and avoided inferring operating limits, an unstated end-of-life criterion, or commercial readiness.

### Engineering result on `a5f48cb`

The first three engineering pairs on this build were excluded because the asset-name substitution changed the sort order in the extracted test. The next comparison preserved the source test's order and used three fresh pairs on the same build. All six final patches passed `git apply --check` against the corrected fixture. The candidate won two pairs and tied one. In one win, waiting for connectivity before retrying avoided a race and the patch asserted the original URL. In the other win, the patch exercised the automatic `online` event handler and explained which behavior the synthetic event leaves unverified. Median duration was 47.944 s for the candidate and 57.153 s for stock Codex. Median output length was 1,549 and 1,364 tokens, respectively. The extracted fixture had no application server or service worker resources. The generated patches were not executed in Chromium.

## Recovery design pilot

The [original design scenario](../../cases/engineering/unclear-acceptance.md) uses its [existing rubric](../../rubrics/engineering.md). The [dispatch queue scenario](../../cases/engineering/queue-recovery.md) uses a [separate evaluator rubric](../../rubrics/engineering-recovery.md) and checks recovery after queue state loss. The executor received only the prompt and context for each scenario. The two cases use synthetic data and exercise design analysis without changing files or executing a recovery.

The three original design observations and three observations on `98b76c5` each passed four of five criteria. The queue baseline on `98b76c5` described ledger reconstruction in detail and left the managed queue without a comparable ordered procedure.

| Engineering build | Design observations passing all criteria | Queue observations passing all criteria |
| --- | ---: | ---: |
| `fda0ec6` | 2/3 | 3/3 |
| `0f2c050` | 1/3 | 3/3 |
| `a5f48cb` | 3/3 | 3/3 |

On `fda0ec6`, one design answer left maintenance responsibilities and the evidence required to verify a shared-store restore underexplained. On `0f2c050`, all three named maintenance owners, while two gave a common or ambiguous recovery procedure without making its applicability to each option explicit. The command traces verified Engineering resource use. Some compound commands printed the full project context before a later Git command returned an error. Each evaluated model turn completed with exit code 0 and zero workspace changes.

On `a5f48cb`, all three design responses attached the recovery procedure to each storage option. They included an operator, a restoration source and a check of the restored record from the relevant readers. The original rubric does not require the responses to establish that enough backup and build history exists in the fictional project. That remains an operational assumption. All three queue responses accounted for missing or stale acknowledgments, held ambiguous jobs and checked the reconciled dispatch set before resuming. These are rubric results for design answers. They do not establish how a real system would recover.

## Windows package checks

The ZIP built from clean revision `a5f48cb` contained the marketplace manifest, receipt, instructions and all 47 verified plugin files. It installed in a separate profile using the CLI bundled with the Windows Codex Desktop app (`0.173.0-alpha.4.1`). Successful read-only turns showed all three explicit skill reads, an implicit Engineering read and a translation with no ErgoSkills resource read observed. The graphical installation flow remains unverified.
