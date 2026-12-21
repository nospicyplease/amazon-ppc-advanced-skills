# Triage Rules

Detailed thresholds, formulas, and decision order for `amazon-wasted-spend-triage`. User-provided thresholds always override these defaults; state which ones you used.

## Definitions

| Term | Formula | Notes |
|---|---|---|
| ACoS | `spend / sales` | Undefined when sales are 0. Show `-`, not 0% or infinity. |
| CVR | `orders / clicks` | Use orders, not units. |
| CPC | `spend / clicks` | Average cost per click, not the bid. |
| Break-even ACoS | `margin before ad spend / price` | If the user gives a margin percentage, that percentage is the break-even ACoS. |
| Target CPA | `price x target ACoS` | Use the advertised ASIN's price. For multi-ASIN ad groups use the spend-weighted average price and say so. |
| Baseline CVR | `orders / clicks` for the advertised ASIN across all campaigns of the same ad type over the window | Needs at least 100 clicks; otherwise use the account. Do not use the ad group's own CVR: the waste being tested drags it down and makes the gate circular. |

## Sample Threshold

An entity must pass the threshold before it can be `true waste`.

1. Click gate: `min_clicks = max(20, ceil(3 / baseline_CVR))`. With a 10% CVR this is 30 clicks. With a 5.4% CVR it is 56 clicks. With a 4% CVR it is 75 clicks. The reasoning: at the expected conversion rate, the entity should have produced about three orders by now. The chance of zero orders by luck is then about 5% (it is about 14% at two expected orders), so zero orders is a signal and not luck.
   - Clearly irrelevant terms may use `max(20, ceil(2 / baseline_CVR))` (20, 37, and 50 clicks at the CVRs above), because the product mismatch is evidence on its own. Irrelevant means the shopper asked for a different product: an accessory the brand does not sell, a wrong size (`extra long yoga mat` when the product is a standard 72 in mat), or a wrong material. Branded, competitor, own-ASIN, and merely broad or price-led terms (`cheap ...`) use the full gate. State which gate each row used.
2. Spend gate (zero-order entities): `spend >= 1.5 x target_CPA`. Both gates must pass. A term with 14 clicks and spend above the gate is still `low-sample noise`.
3. Above-break-even entities with orders: need `orders >= 3`, or `clicks >= min_clicks` and `ACoS > break-even ACoS`. One large order or one expensive order does not qualify.
4. Irrelevant query family: when every term covered by a proposed negative phrase is irrelevant, the family can pass the gates in aggregate (sum of clicks and spend), even if one variant alone is below them. This applies only to `negative_phrase` rows.
5. High-price products (price above 100 in the account currency) or long consideration cycles: raise the click floor to 30 and say why.

If baseline CVR cannot be computed, use 20 clicks and lower confidence. If price or target ACoS is missing, there is no spend gate: use the click gate only and ask for the target.

## Decision Order

Apply in order. The first match sets the bucket.

1. Ad type blended or unknown: stop. Mark `NEEDS_DATA` until SP, SB, and SD are separated.
2. Branded term, own-brand target, or own-ASIN target: `brand defense`.
3. Launch-tagged campaign, or advertised ASIN inside its launch window (default 90 days from launch date unless the user says otherwise): `launch support`.
4. Campaign with a declared strategic role (conquest, category defense, deliberate discovery) and a stated ACoS tolerance: `strategic`. A role with no stated tolerance is `strategic` with an `investigate` row asking for the tolerance. A harvest or discovery-source label (for example `discovery_source` on an auto campaign) is not a strategic role by itself: clearly irrelevant terms in it can still be `true waste`.
5. Fails the sample threshold: `low-sample noise`.
6. Passes the threshold and any of:
   - irrelevant to the advertised product (wrong product type, accessory the brand does not sell, wrong audience), or
   - zero orders past the spend gate, or
   - ACoS above break-even ACoS with enough orders (rule 3 above):
   `true waste`.
7. Otherwise: `not waste`. List it in the classification table; no action row. Above target ACoS but below break-even is an efficiency question for bid or growth work, not waste.

When protection data is missing, steps 2-4 are best effort. Anything that might match goes to `NEEDS_DATA`, not to step 6.

## Choosing The Action For True Waste

Pick the narrowest action that stops the waste.

| Situation | Action | Notes |
|---|---|---|
| Irrelevant search term, one query | `negative_exact` | Scope to the ad group that spends on it; campaign scope only if several ad groups in the campaign spend on it. |
| Irrelevant query family (several irrelevant variants) | `negative_phrase` | Only after the blast-radius check passes. |
| Relevant term or target above break-even, with orders | `bid_down` | Keep it running; the term sells, it is just too expensive. |
| Keyword or product target, zero orders, passes click gate and `spend >= 2 x target_CPA` | `pause` | Only when the entity is not protected and has 0 orders in the window. If it has 1 order, `bid_down` instead. |
| Keyword or product target, zero orders, between 1.5x and 2x target CPA | `bid_down` | Give it one more step before a pause. |
| Waste explained by a structural issue (wrong ASIN advertised, listing suppressed, out of stock, Featured Offer lost) | `investigate` | Cutting ads hides the real problem. |

Do not pause a search term; search terms are controlled with negatives. Do not pause an ad group or campaign from this skill; recommend `investigate` and leave structural changes to the operator.

## Bid-Down Math

- `step_ratio   = target_ACoS / actual_ACoS          (use break-even ACoS if no target)`
- `step_ratio   = max(step_ratio, 0.70)              (10+ orders: never cut more than 30% in one step)`
- `step_ratio   = max(step_ratio, 0.85)              (under 10 orders: never more than 15%)`
- `proposed_bid = round_down(current_bid x step_ratio, 0.01)`
- `proposed_bid = max(proposed_bid, marketplace minimum bid)`

For zero-order bid-downs, use a fixed 15% step. Show the current bid, the step ratio, and the proposed bid in the row. If the current bid is missing, the row is `NEEDS_DATA`.

Placement modifiers and bidding strategy also raise effective CPC. If the targeting report shows CPC above the bid, note that the bid may not be the main lever and add an `investigate` row for placement or bidding strategy.

## Waste Dollar Figure

Report true waste as a number so the operator can size the problem:

- `zero-order true waste      = spend`
- `above-break-even waste     = spend - (sales x break-even ACoS)`

If only target ACoS is known (no margin), label the second figure "spend above target" and do not call it unprofitable. Report strategic spend above its tolerance separately as "strategic overspend", not as waste. Never add brand defense, launch support, or low-sample spend to the waste figure.

## Monitoring Defaults

| Action | 7-day check | 14-day check | Rollback |
|---|---|---|---|
| `negative_exact` / `negative_phrase` | Blocked term spend is 0; no covered term with orders lost impressions. | Ad group orders did not drop more than its spend dropped. | Remove the negative if a covered converting term lost orders. |
| `bid_down` | Clicks fell less than 50%; ACoS moving toward target. | ACoS at or below target, orders not down more than 30%. | Restore half the cut if orders fell more than 30%. |
| `pause` | Entity spend is 0; ad group spend did not shift to a worse entity. | Ad group ACoS improved. | Re-enable at the lower bid if ad group orders fell. |
| `monitor` | Re-check at the threshold. | Re-classify. | None. |

## Common Failure Modes

- Calling a 9-click term waste because it has zero orders.
- Counting sales revenue as orders.
- Using a phrase negative where an exact negative would do.
- Adding launch spend to the waste total because its ACoS is above the mature target.
- Bid-down on an entity whose CPC is already above its bid because of placement modifiers.
- Reporting a waste figure without stating the margin or target behind it.
