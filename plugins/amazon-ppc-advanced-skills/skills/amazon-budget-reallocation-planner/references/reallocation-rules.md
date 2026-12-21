# Reallocation Rules

Detailed thresholds, formulas, and decision order for `amazon-budget-reallocation-planner`. User-provided thresholds always override these defaults; state which ones you used. Protection and inventory gates are in [Protection and inventory gates](protection-and-inventory-gates.md).

## Definitions

| Term | Formula | Notes |
|---|---|---|
| Average daily spend | `spend / days in window` | Use days the campaign was enabled if it started mid-window, and say so. |
| Budget utilization | `average daily spend / daily budget` | Use the window average, not one day. Amazon can let a single day run above the daily budget, so one day over 100% says little. |
| Capped | `utilization >= 0.90` and (`days_out_of_budget >= 7` in 30 days, or `average out-of-budget hours >= 2`) | Without out-of-budget data, use `utilization >= 0.95` as a proxy and lower confidence. |
| Headroom estimate | `average daily spend x oob_hours / (24 - oob_hours)` | Unmet demand at the hours the campaign was live. Overstates demand when the missed hours are overnight; treat it as a ceiling, not a forecast. |
| ACoS | `spend / sales` | Undefined when sales are 0. |
| CPA | `spend / orders` | |
| Marginal CPA | `CPA x 1.25` | Extra budget buys lower-intent traffic. Use the user's factor if given. |
| Break-even ACoS | `margin before ad spend / price` | If the user gives a margin percentage, that percentage is the break-even ACoS. |
| Incremental ACoS | `(spend_after - spend_before) / (sales_after - sales_before)` | The test for whether added budget paid off. Compare equal-length windows. |

## Total Budget Constraint

Read the constraint two ways and check both unless the user says otherwise:

1. **Budget total**: `sum(proposed daily budgets) <= sum(current daily budgets) + allowed increase`.
2. **Expected spend**: `sum(real_spend_change_est) <= allowed increase`.

A plan can pass the budget total and still raise real spend, for example by trimming unused budget and adding it to a capped campaign. Show both lines in the Budget Balance.

Leftover freed budget goes to a `reserve` line. Do not spread it across campaigns that did not pass the recipient rules just to spend it. Name the gated recipient the reserve is waiting for. Check reserve funding against the real-spend slack, not only the budget total.

If the user asks to keep spend flat and the plan's real spend change is positive, scale increases down in proportion until it is not.

## Recipient Rules

A campaign is a `recipient` only when all of these pass:

1. Not `protected` (protected campaigns receive budget only when their owner asks).
2. Capped (definition above).
3. `ACoS <= target ACoS`. Without a target, `ACoS <= break-even ACoS - 5 points`. Without either, `NEEDS_DATA`.
4. `orders >= 20` in the window. Fewer orders: `hold` with a re-check date.
5. Inventory gate passes for every advertised ASIN (see the gates reference).
6. Featured Offer / Buy Box is held by the seller and the listing is active, where that data exists.
7. No unresolved wasted-spend triage rows on the same campaign. Fix the waste first.

Fails 5 or 6 only: `gated recipient`.

## Sizing An Increase

- `step_cap      = current_budget x 0.30`
- `headroom_cap  = headroom estimate (skip if out-of-budget hours are missing)`
- `inventory_cap = max added spend that keeps days of supply at the gate (see gates reference)`
- `increase      = round_down(min(step_cap, headroom_cap, inventory_cap), 1 currency unit)`

When several recipients compete for limited freed budget, rank by ACoS (lowest first), then by out-of-budget hours (highest first).

## Donor Rules

Check in this order. The first match sets the donor type.

| Donor type | Condition | Proposed budget | Real spend freed |
|---|---|---|---|
| Unused budget | `utilization < 0.70`, `days_out_of_budget = 0`, not protected | `round_up(max(average daily spend x 1.25, peak daily spend), 1)` | About 0. This frees budget, not spend. |
| Isolated waste | Wasted-spend triage found true waste in the campaign, and ACoS after removing it is still above target | `current - min(daily true waste, current x 0.30)`, rounded up | `average daily spend - proposed budget`, if the campaign is capped; else about 0 |
| Strategic over tolerance | Declared conquest, category defense, or discovery role with ACoS above its stated tolerance over the whole window | `round_up(current x 0.70, 1)` | `average daily spend - proposed budget`, if capped |
| Blocked growth | The advertised ASIN fails the inventory gate, has lost the Featured Offer, or has a listing blocker; the campaign is not that ASIN's most efficient campaign | `round_up(current x 0.70, 1)` | `average daily spend - proposed budget`, if capped |
| Above break-even | Not protected, `ACoS > break-even ACoS`, `orders >= 20`, no triage output | `round_up(current x 0.70, 1)` and an `investigate` row to use `amazon-wasted-spend-triage` | `average daily spend - proposed budget`, if capped |

Notes:

- Isolated waste: if ACoS after removing the triage waste is at or below target, do not cut the budget. The negatives alone let the campaign re-spend on better traffic.
- Strategic over tolerance: a bid-down is usually the better lever. Pair the budget cut with the triage bid-down row and ask the campaign owner to confirm.
- Blocked growth: when stock is the constraint, units should sell through the cheapest channel. Cut the ASIN's least efficient campaign and keep its most efficient one.
- Above target but below break-even is not a donor by itself. It is an efficiency question for bids.
- Fewer than 20 orders and below the click gate of the triage skill: `hold`, not donor.

## Step Caps And Rounding

- Decreases: at most 30% per step, rounded up to the whole currency unit (the gentler cut). Exception: an unused-budget trim may cut more because the new budget stays above peak daily spend, so delivery does not change.
- Increases: at most 30% per step and at most the headroom estimate, rounded down to the whole currency unit.
- Never propose a budget below the marketplace minimum.
- A second step needs a fresh window: at least 7 days after the first step's readback.

## Execution Sequence

1. Decreases, in any order. Read back each budget.
2. Recompute the constraint with read-back values.
3. Increases, ranked as above, only if step 2 still passes.

If a decrease fails readback, hold the increases it funds.

## Monitoring Defaults

| Action | 3-day check | 7-day check | 14-day check | Rollback |
|---|---|---|---|---|
| `budget_decrease` (real spend) | Readback matches; daily spend at or below the new budget. | Orders fell no more than spend fell, in percent; ACoS moving toward target. | ACoS at or below where it was; no protected campaign lost impressions. | Restore half the cut if orders fell more than spend, in percent. |
| `budget_decrease` (unused budget) | Readback matches; out-of-budget hours still 0. | Out-of-budget hours still 0. | Same. | Restore the old budget if the campaign runs out of budget on 2 or more days. |
| `budget_increase` | Readback matches; out-of-budget hours fell; spend rose. | Incremental ACoS at or below break-even; days of supply at or above the gate. | Incremental ACoS at or below target x 1.2; orders rose. | Revert to the old budget if incremental ACoS is above break-even at day 7, or days of supply drop below the gate. |
| `hold` / `monitor` | None. | Re-check the trigger. | Re-classify. | None. |

Re-check the total budget constraint at every checkpoint.

## Common Failure Modes

- Counting a cut on an unused budget as freed spend, then adding that amount to a capped campaign and raising real spend.
- Raising a campaign's budget when it is not out of budget.
- Funding a winner whose ASIN has 18 days of supply.
- Cutting brand defense because its ACoS is "too low to need the budget" or launch because its ACoS is above mature break-even.
- Spreading leftover budget across weak campaigns to keep the total flat.
- Moving 50% or more in one step.
- Increasing before the funding decreases are read back.
