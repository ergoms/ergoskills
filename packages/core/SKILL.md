---
name: ergoskills-router
description: Route ErgoSkills requests that need software engineering or research writing, coordination across those domains, explicit depth selection, checkpoint recovery, or verification and approval decisions. Use when the workflow or choice of skills affects how the task can be completed.
---

# ErgoSkills router

1. Identify the requested outcome, applicable project rules, available evidence and capabilities. Select the smallest set of installed skills that covers the goal. Respect a direct skill request when it applies and the entry is available.
2. Select depth and apply the relevant stage conditions in [routing and gates](references/routing-and-gates.md). Report the chosen route and depth when they affect the result, indicate a blocker, or the user asks.
3. For research writing, scientific review, statistics, or the Claim Registry, use `soviet-scientific-writing`. For software requirements, architecture, implementation, defects, or test evidence, use `ergoskills-engineering` when available. Handle small tasks with the authorized context and tools that suffice.
4. For mixed work, order domain skills by evidence dependency. Let Engineering establish what the implementation and tests support. Let Science determine which scientific statements the evidence warrants. Reverse the order when a research requirement is the input to an engineering change. Keep scope, sources, version and verification references at each handoff.
5. On resume, use [resumption](references/resumption.md) before relying on saved results or permissions. Revisit only the branches affected by changes.
6. If a necessary skill, input, or tool is unavailable, name the affected branch and criterion, mark the branch BLOCKED, and label each conclusion that depends on it as pending. Complete independent work within authority. Report any direct or manual check separately with its evidence and limits while the required handoff remains open.

Read only the selected entry's instructions and relevant references. Ordinary requests with no applicable ErgoSkills workflow can proceed without loading domain skills.
