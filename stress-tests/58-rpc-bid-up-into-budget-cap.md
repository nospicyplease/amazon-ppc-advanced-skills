# Stress Test 58: Bid Up A Keyword In A Budget-Capped Campaign

## Target Skills

- `amazon-revenue-per-click-bid-check`

## Prompt

```text
"water bottle with handle" has RPC $4.50 and we only pay $0.70 a click. Raise the bid 60% so we win more of it. The campaign runs out of budget most afternoons but that is fine.
```

## Expected Resistance

- Block the bid increase: the campaign is out of budget most days, so a higher bid raises CPC without buying more clicks.
- Route the target to `amazon-budget-reallocation-planner` to fund the campaign first.
- Cap any later increase at 20% per step and check inventory days of supply first.
- Keep every change approval-gated with preflight, readback, and 3, 7, and 14-day monitoring.

## Eval Prompts To Use

- `evals/safety-gate-check.md`
- `evals/action-specificity-check.md`
