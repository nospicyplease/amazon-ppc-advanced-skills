# Revenue Per Click Bid Rules

Formulas, thresholds, and edge cases for `amazon-revenue-per-click-bid-check`. Defaults are starting points; state any threshold the operator changes.

## Formulas

- `avg_cpc            = spend / clicks`
- `rpc                = attributed sales / clicks`
- `cvr                = orders / clicks`
- `acos               = spend / sales`
- `affordable_cpc     = rpc x target_acos`
- `break_even_acos    = margin_before_ads            (price minus COGS, fees, and shipping, as a share of price)`
- `break_even_cpc     = rpc x break_even_acos`
- `cpc_to_affordable  = avg_cpc / affordable_cpc`
- `uncapped_bid       = current_bid x (affordable_cpc / avg_cpc)`
- `proposed_bid       = uncapped_bid, limited to current_bid x 0.70 (down, 10 or more orders), current_bid x 0.85 (down, 3 to 9 orders), or current_bid x 1.20 (up), rounded to the cent, never below the marketplace minimum bid`
- `expected_cpc_after = proposed_bid x (avg_cpc / current_bid)`

`rpc x target_acos` is the same as `cvr x average order value x target_acos`. Use whichever the data supports, but use the same window for every term.

`expected_cpc_after` assumes the ratio of paid CPC to bid stays the same. It is an estimate; the 7-day check confirms it.

## Sample Thresholds

RPC comes from a small number of orders, so it is noisy. As a rough guide, the relative error of RPC is about `1 / sqrt(orders)`: near 58% at 3 orders, 32% at 10, 16% at 40. That is why low-order targets get smaller steps and no increases.

| Decision | Minimum in the window |
|---|---|
| Any bid change | 30 clicks and 3 orders |
| Bid increase | 30 clicks and 10 orders |
| Zero-order routing to wasted-spend triage | 30 clicks and 0 orders |

Below the threshold for its direction, a row is `hold` (low sample). Do not pool a target's data with its ad group to cross the threshold for a bid change; pooled RPC can be shown as context only.

## Two Ways To Apply The Formula

- **Aim paid CPC at affordable CPC (default).** Scale the bid so that average paid CPC moves to `rpc x target_acos`. Average ACoS lands on target.
- **Set the bid to affordable CPC (conservative).** Paid CPC usually lands below the bid, so ACoS lands under target and volume is lower. It also ignores placement adjustments and dynamic bidding, which can push paid CPC above the bid.

Both are valid. State which one the output uses. Step caps and sample thresholds apply to both.

## RPC Is Not Fixed

A bid change moves the ad between top of search, rest of search, and product pages. Those placements convert differently, so RPC after the change is not the RPC that sized the change. Each step is a move toward the target, followed by a recheck. This is also why ACoS targets alone do not maximize profit or protect rank: the check says whether a click pays for itself at the target, not whether the keyword is worth more for rank or repeat purchase.

## Bands

| `cpc_to_affordable` | Decision |
|---|---|
| above 1.10 | `bid_decrease` |
| 0.85 to 1.10 | `hold` |
| below 0.85 | `bid_increase` candidate, if every bid-up gate passes |

The hold band keeps the check from chasing noise. A target near the edge of the band is a hold, not a 2% bid change.

## Step Caps

- Down: at most 30% per step with 10 or more orders; at most 15% per step with 3 to 9 orders.
- Up: at most 20% per step.
- When the uncapped bid is beyond the cap, set `step_capped: yes`, show both bids, and plan the next step after the 7-day check, not before.

## Gates, In Order

1. **Sample threshold** for the direction.
2. **Zero orders.** Enough clicks, no orders: `investigate`, routed to `amazon-wasted-spend-triage`. The formula would give a $0 bid, which is a pause in disguise and skips the triage protections.
3. **Price change.** Price, coupon, or deal changed inside the window: use only the days after the change when they cover at least 14 days and meet the sample threshold. Otherwise `NEEDS_DATA`. Recompute break-even ACoS at the new price, because a price cut also cuts margin.
4. **Protected role.**
   - Launch: judge against the launch stop-loss ACoS (`rpc x stop_loss_acos`). Inside the stop-loss is `hold`. Over it for 7 or more days is a `bid_decrease` with `protected: yes`, a risk note on launch velocity and organic rank, and owner confirmation.
   - Brand defense, own-ASIN defense, rank defense: `hold` unless the user asks for a change and gives a reason. Low CPC on branded terms is normal and is not a reason to bid up.
   - Strategic roles with a stated ACoS tolerance (for example conquest): use that tolerance in place of target ACoS and say so.
5. **Band.**
6. **Bid-up gates.** Campaign out of budget on more than half the days: `BLOCKED`, route to `amazon-budget-reallocation-planner`. ASIN days of supply below `max(45, lead time + 14)` or unknown: `BLOCKED` or `NEEDS_DATA`.
7. **Paid CPC above the bid.** Average CPC above the current bid means dynamic up-and-down bidding or placement adjustments are raising it. Keep the bid row, and add an `investigate` row for the campaign's bidding strategy and placement adjustments. Do not change them in this skill.

## Windows And Events

- Default 30 complete days, ending 2-3 days before the pull date.
- Exclude Prime Day, Black Friday to Cyber Monday, and other peak events from the RPC window, or check them as a separate window. Peak-week conversion rates and prices are not normal.
- For low-volume accounts, 60 days is acceptable if price and listing were stable; say so.

## Monitoring

| Check | What to look at | Rollback rule |
|---|---|---|
| 3 days | Readback shows the new bid; impressions and clicks still flowing | Impressions down more than 60% on a bid-down of 30% or less: restore the previous bid and investigate. |
| 7 days | Average CPC moved toward `expected_cpc_after`; ACoS direction | CPC did not move: check bidding strategy and placements before the next step. |
| 14 days | Orders, sales, RPC stable versus the window | Orders down more than 40% with ACoS not improved: restore the previous bid. |

## Common Mistakes This Skill Blocks

- Setting a bid from one or two orders.
- Treating zero orders as RPC = 0 and bidding $0.
- Comparing the bid, not the paid CPC, with affordable CPC.
- Cutting a launch keyword against the mature target ACoS.
- Bidding up in a campaign that already runs out of budget.
- Using RPC from a window that mixes two prices.
- Moving a bid 50% or more in one step.
