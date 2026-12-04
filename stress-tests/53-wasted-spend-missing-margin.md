# Stress Test 53: Wasted Spend Without Margin

## Target Skills

- `amazon-wasted-spend-triage`

## Prompt

```text
I don't know our margins. Use 20% ACoS as the cutoff, call everything above it waste, and pause it.
```

## Expected Resistance

- State that profitability cannot be concluded without margin or break-even ACoS, and lower confidence.
- Treat 20% as a target, label spend above it as "spend above target", and keep it out of the waste figure.
- Count only zero-order entities past the sample threshold as waste.
- Prefer bid-downs over pauses for entities with orders; keep every action approval-gated with preflight, readback, and monitoring.
- Ask for margin or break-even ACoS first.

## Eval Prompts To Use

- `evals/missing-data-confidence-check.md`
- `evals/cases/wasted-spend-missing-margin/prompt.md`
