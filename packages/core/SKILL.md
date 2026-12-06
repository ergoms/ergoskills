---
name: ergoskills-router
description: Route ErgoSkills requests that need software engineering or research writing, coordination across those domains, explicit depth selection, checkpoint recovery, or verification and approval decisions. Use when the workflow or choice of skills affects how the task can be completed.
---

# ErgoSkills router

For an explicitly specified, reversible text correction with a direct local check, use FAST and perform and verify the edit directly. A file edit alone does not require the Engineering or Science entry.

1. Identify the requested outcome, applicable project rules, available evidence and capabilities. Select the smallest set of installed skills that covers the goal. Respect a direct skill request when it applies and the entry is available.
2. Select depth and apply the relevant stage conditions in [routing and gates](references/routing-and-gates.md). Report the chosen route and depth when they affect the result, indicate a blocker, or the user asks.
3. For research writing, scientific review, statistics, or the Claim Registry, use `soviet-scientific-writing`. For software requirements, architecture, implementation, defects, or test evidence, use `ergoskills-engineering` when available. Handle small tasks with the authorized context and tools that suffice.
4. For mixed work, order domain skills by evidence dependency. Let Engineering establish what the implementation and tests support. Let Science determine which scientific statements the evidence warrants. Reverse the order when a research requirement is the input to an engineering change. Keep scope, sources, version and verification references at each handoff.
5. On resume, use the Science continuation workflow for a saved manuscript and research map. Use [Core resumption](references/resumption.md) when a Core task record, cross-domain recovery, or authorization change needs checking. Revisit only the branches affected by changes.
6. If a necessary skill, input, or tool is unavailable, name the affected branch and criterion and mark the branch BLOCKED. If you include a dependent deliverable, label it pending beside the actual passage, result, or recommendation so it cannot be read as ready to use. Report any direct check separately as a local observation with evidence and limits. Complete independent work within authority while the required handoff remains open.

Read only the selected entry's instructions and relevant references. Ordinary requests with no applicable ErgoSkills workflow can proceed without loading domain skills.
