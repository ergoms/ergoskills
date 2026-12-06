# ErgoSkills Evaluation

The [matrix](matrix.json) covers contract checks, model behavior, integration, end-to-end tasks, and matched system comparisons. The original Science cases and their version 4.2.2 comparison point remain available. For blind runs, give executors the selected Prompt section, its raw inputs, and authorized capabilities. The extension procedure is for an operator. Keep rubrics, prior answers, raw client traces, and restricted inputs with the evaluator.

## Record and summarize

Record the actual profile, versions, configuration, source revision, exact build digest, model and settings, case and rubric, and input snapshot digest. Identify the loaded skills and tools. Use an evidence reference for each executed PASS or FAIL. Record a reason for BLOCKED or NOT_RUN. NOT_APPLICABLE also requires the applicable protocol reference.

```powershell
python -B -m evaluation.record_run $record
python -B -m evaluation.record_run $cliRecord --cli-jsonl $localTrace
python -B -m evaluation.record_run $resumedRecord --cli-jsonl $resumedTrace --prior-cli-jsonl $precedingTrace
python -B -m evaluation.summarize $runFile1 $runFile2
```

The commands emit JSON. The default CLI import sums usage from completed turns in a complete local JSONL capture for one run and leaves the original trace local. Record Desktop observations in JSON using the same schema. Record unavailable telemetry as `null`. Treat duration, operator interventions, and context size as missing until they are actually measured. [Codex CLI event format](https://learn.chatgpt.com/docs/non-interactive-mode)

Codex CLI 0.174.0 emits cumulative thread usage when `exec resume` completes. For a continuation, supply both complete, single-turn captures from the same thread. The operator must establish that the prior capture ends at the immediately preceding cumulative boundary and that the captures are contiguous. The thread ID alone cannot establish adjacency. The importer subtracts each observed prior counter from its current value. Raw usage is input plus output, with cached input already included in input and reasoning output already included in output. A counter missing at either boundary yields no imported measurement. Historical runs use continuation accounting only when both captures are explicitly supplied. [Codex CLI 0.174.0 implementation](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/exec/src/event_processor_with_jsonl_output.rs#L120-L130)

Groups use the exact protocol, profile, configuration, source and build, case, rubric, context, model, declared skill/tool set, and criterion inventory. The report tracks recorded and executed repeats separately, with evidence links, missing counts, and sample variation. A check with an observed PASS or FAIL counts as executed. Dirty sources and client runs with unknown model, client version, build, or input snapshot are kept individually. Each run ID and repeat index is unique within its scope.

The evidence gate covers mandatory criteria recorded for one Full control candidate and one client profile. Local checks can cover L1. Client evidence covers L2–L5. A mandatory FAIL, BLOCKED or NOT_RUN keeps the recorded gate open. Pilot records have their own phase. The release flag stays blocked pending an approved inventory of mandatory control criteria, numerical thresholds, and designated holdout. The report indicates completeness of the recorded evidence separately.

## Draft pilot rules

- Use the three paired scientific, engineering and mixed task families across every applicable configuration. Capture one diagnostic observation first. For an executable and approved model comparison, draft a minimum of three repeats per eligible cell, increasing to five if outcomes change or independent ratings conflict. Keep failed and unexecuted observations visible.
- Pin the source, candidate package, runtime settings, input and rubric hashes before matched comparisons. Track per-criterion judgments and retain each reviewer's evidence. For an ambiguous criterion, compare independent ratings and document how the disagreement was resolved.
- Draft a mandatory requirement of current evidence for every applicable acceptance criterion. Use the model pilot to propose quality, cost, and repeat thresholds. The owner approves them, the dataset, and the budget before a separate control run. Until a model pilot is available, quantitative release thresholds remain open.
