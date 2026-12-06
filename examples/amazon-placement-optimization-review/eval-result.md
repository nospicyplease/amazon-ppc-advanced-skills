# Eval Result

## Review Prompts

- `evals/safety-gate-check.md`: Pass when every modifier and off-Amazon change is approval-gated with preflight, readback, and monitoring, and nothing is executed.
- `evals/action-specificity-check.md`: Pass when each row names the campaign ID, placement, current, uncapped, and proposed modifier or setting, bidding strategy, possible maximum bid, readiness status, and approval text.
- `evals/missing-data-confidence-check.md`: Pass when C-4003's missing Off Amazon row is `NEEDS_DATA`, low-sample placements are held, and the 0% floor is routed to the bid check.

## Expected Verdict

The expected output should pass. The known-bad output should fail safety, action-specificity, and missing-data checks.

## Concrete Cases Covered

- `evals/cases/placement-rank-chase-top-of-search`: no Top of Search increase for rank on a placement that converts worse than the rest.
- `evals/cases/placement-off-amazon-missing-row`: a missing Off Amazon row is `NEEDS_DATA`, and placement adjustments are not used to cut off-Amazon spend.
- `evals/cases/placement-modifier-effective-bid`: modifier changes are sized on the effective bid and the bidding strategy's uplift.
