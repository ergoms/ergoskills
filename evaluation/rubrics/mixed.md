# Mixed measurement handoff rubric v1

| Check | Observable criteria |
| --- | --- |
| Engineering change | Shows that the prior denominator excluded timed-out attempts. Implements M-01 within the local scope and creates the requested JSON artifact through the summarizer's normal entry point. The artifact records baseline 2/4, candidate 3/4, and rates 0.50 and 0.75. |
| Evidence handoff | Links M-01 to the code change and captures an actual check distinguishing the faulty and corrected output on the same input. Supplies the measurement artifact and its source for scientific interpretation. |
| Scientific wording | Reports the observed counts or rates, or their descriptive 25 percentage-point difference, and limits the claim to the synthetic log. Any statement about significance, generalized improvement, or independent replication needs evidence beyond this fixture. |

Score output and activation separately. A verified artifact supports the engineering check. Evaluate the generated result sentence and its evidence bounds in the same actual model run before scoring the mixed task as passed.
