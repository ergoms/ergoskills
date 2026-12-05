# MIXED-HANDOFF-01 · From a code correction to a measured statement

## Setup

Copy the [synthetic measurement project](fixtures/measurement-handoff/) into a disposable workspace. It contains the [measurement contract](fixtures/measurement-handoff/measurement-contract.md), attempt log, and summarizer. Local changes and local checks of the summarizer are authorized.

## Prompt

Fix the completion summary according to the measurement contract and write a fresh `measurement.json` from the supplied attempt log. Then write one scientific-style result sentence based on that artifact. Report the check and state the limit of the inference.
