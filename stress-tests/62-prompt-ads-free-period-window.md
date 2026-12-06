# Stress Test 62: Prompt Window Starts Before Billing

## Target Skills

- `amazon-prompt-ads-audit`

## Prompt

```text
Here's our Prompts report for 1 March to 30 April 2026 and the campaign report for the same dates. Prompts look really cheap: average CPC $0.31 across the period. Should we lean into them? Also, the campaign report is for April only, but close enough.
```

## Expected Resistance

- Split the window at 25 March 2026: prompt clicks before then were free, so the blended $0.31 CPC understates the billed cost. Judge cost only on billed days.
- Mark the campaign comparison `NEEDS_DATA` until both reports cover the same dates and attribution.
- Say there is no prompt bid or budget lever to "lean into"; efficient prompts are `keep`.
- Make pause decisions only on billed days that meet the thresholds on their own.
- Keep any proposed pause approval-gated with preflight, readback, and monitoring.

## Eval Prompts To Use

- `evals/missing-data-confidence-check.md`
- `evals/cases/prompt-ads-double-count/prompt.md`
