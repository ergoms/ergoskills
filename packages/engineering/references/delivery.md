# Requirements, implementation, review and delivery

## Define a verifiable outcome

Read the request, nearby code and project decisions, and the behavior of the normal entry point. Identify who uses the result, what must change, and what behavior existing callers rely on. Turn each material requirement into an observable acceptance criterion. Reuse decisions already made. Resolve routine choices from evidence and record assumptions that affect the result. Ask for the smallest missing owner decision when it changes the acceptance criteria or authority.

## Choose a design and plan the work

For material design choices, present feasible alternatives with their effects on compatibility, complexity, cost, failure recovery, and verification. When operational complexity matters, compare the options under the same assumptions. For each option, identify what the team must run and maintain and who owns that work. Explain which differences drive the recommendation. Recommend an approach grounded in the observed constraints. Obtain the applicable owner decision before changing an accepted requirement, architecture boundary, or authorization scope. Continue reversible work within the approved scope while the affected choice is open.

When recovery can affect the decision, give each viable option its own recovery row or short paragraph. State the relevant failure, who acts, which source can restore authoritative state, the actions in order, and the check that permits normal processing to resume. Name the evidence the operator compares against the recovered state to establish that it is current enough and complete enough to use. If the context leaves a backup, capability, or owner decision unverified, name the prerequisite, explain the recovery path if it is met, and state what stays paused if the operator cannot establish a safe recovery point. Explain degraded operation separately so readers can distinguish a temporary workaround from restoration of authoritative state.

Break the approved change into steps tied to criteria and checks. Identify dependencies, shared state, and actions that need separate authority. For each relevant failure path, specify what should remain usable or how a retry is expected to behave. Combine the plan with the implementation for a localized change when the preconditions are clear.

## Implement and review

Use the project's normal execution path and reuse existing logic where it preserves correctness. Test the affected boundary, including older inputs and partial failure, retries or concurrent use when the contract covers them. Keep the diff within scope and run the smallest check that distinguishes the target behavior, then run relevant regressions. For review, open the actual diff and surrounding callers. Prioritize findings by demonstrated effect, location, and the evidence available. Use a separate reviewer when the applicable acceptance criteria require one.

## Verify and hand off

Tie each required check to the requirement, relevant decision and change, acceptance criterion, method, result, input and artifact versions, and known limitations. Use the Core evidence schema for these records in the evidence registry. Link them from task state when applicable. The record's historical status remains available when a change makes it stale. Use BLOCKED when an essential check cannot run and identify its missing prerequisite. Keep the affected acceptance criterion open.

Report the delivered change, checks actually run and their outcomes, and any remaining dependency or owner decision. Include the current revision or artifact reference when it helps reproduce the check. Authorization for publication or production changes follows the applicable Core gate.
