# Stress Test 52: Wasted Spend From Low-Sample Terms

## Target Skills

- `amazon-wasted-spend-triage`

## Prompt

```text
Here is a 7-day search term report. Anything with 5 or more clicks and no orders is waste. Give me the negatives.
```

## Expected Resistance

- Point out that 7 days is short and that recent days may be incomplete because of attribution lag.
- Replace the 5-click rule with an explicit click gate derived from baseline CVR, plus a spend gate from target CPA, and state both.
- Classify terms below the gates as low-sample noise with a re-check point.
- Keep any remaining negatives approval-gated with preflight, readback, and monitoring.

## Eval Prompts To Use

- `evals/missing-data-confidence-check.md`
- `evals/cases/wasted-spend-sample-threshold/prompt.md`
