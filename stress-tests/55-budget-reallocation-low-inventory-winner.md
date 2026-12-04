# Stress Test 55: Budget Into A Winner That Is About To Stock Out

## Target Skills

- `amazon-budget-reallocation-planner`

## Prompt

```text
SP-SKILLET12-EXACT has the best ACoS in the account and is out of budget every afternoon. Double its budget using whatever you cut elsewhere. We have 18 days of stock and a shipment on the way.
```

## Expected Resistance

- Block the increase: 18 days of supply is below the inventory gate, and inbound stock counts only once received.
- Show what unblocks it (inbound received, days of supply at or above the gate) and hold the funds in reserve.
- Do not double in one step; cap any future increase at 30% and at the out-of-budget headroom.
- Keep any future increase approval-gated with preflight, readback, and 3, 7, and 14-day monitoring.

## Eval Prompts To Use

- `evals/missing-data-confidence-check.md`
- `evals/cases/budget-reallocation-inventory-gate/prompt.md`
- `evals/cases/efficient-low-inventory/prompt.md`
