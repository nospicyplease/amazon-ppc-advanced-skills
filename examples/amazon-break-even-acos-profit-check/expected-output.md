# Expected Output

## 1. Data Coverage And Assumptions

- Account `example_us`, US, USD, FBA. Window 2026-10-29 to 2026-11-26: settlements `31029000101` and `31029000102`, both complete. Ads report covers the same dates and was pulled 2026-12-01, so ad sales are settled. Black Friday is outside the window.
- Costs: landed COGS and inbound per unit from `unit-costs.csv`. `LM-SHARP-1` has none.
- Taxes excluded: tax and marketplace facilitator tax rows net to 0.00 for every SKU.
- Returns: refunded units are not resold, so their COGS stays lost. Refunds are counted as posted in the window.
- Excluded from SKU costs: `Cost of Advertising` -700.00 (billing timing; ad spend comes from the ads report). Below the line: storage -58.40, subscription -39.99, warehouse damage reimbursement +18.40.
- SB `C-9010` (120.00) has no per-ASIN split and stays unallocated.
- Thresholds: 30 clicks and 3 orders on a SKU's ads before an ads verdict; 20 units for a settled break-even.
- Confidence: high for LM-BOARD-L and LM-GLASS-2PK, medium for LM-BOARD-M (depends on SB split) and LM-BOARD-XL-END (22 units), none for LM-SHARP-1.

## 2. Settlement Reconciliation

| Bucket | 31029000101 | 31029000102 | Total |
|---|---:|---:|---:|
| Product sales (principal - promotions) | 2,346.08 | 2,741.99 | 5,088.07 |
| Tax and facilitator tax | 0.00 | 0.00 | 0.00 |
| Amazon fees (commission, FBA) | -855.35 | -974.35 | -1,829.70 |
| Refunds (net) | -74.77 | -210.22 | -284.99 |
| Storage, subscription, reimbursement | -58.40 | -21.59 | -79.99 |
| Cost of Advertising (excluded) | 0.00 | -700.00 | -700.00 |
| Settlement total | 1,357.56 | 835.83 | 2,193.39 |

Every line is classified. No unknown descriptions.

## 3. Break-Even Table

| SKU | Units | Product sales | Fees | Refund cost | COGS + inbound | Contribution | Per unit | Break-even ACoS | Naive break-even |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LM-BOARD-L (B0SYNTH901) | 72 | 2,519.28 | 817.20 | 61.58 (2 refunds) | 576.00 | 1,064.50 | 14.78 | 42.3% | 44.7% |
| LM-BOARD-M (B0SYNTH902) | 50 | 1,249.50 | 437.50 | 175.92 (8 refunds, 16%) | 300.00 | 336.08 | 6.72 | 26.9% | 41.0% |
| LM-BOARD-XL-END (B0SYNTH903) | 22 | 659.78 | 222.20 | 26.39 (1 refund) | 165.00 | 246.19 | 11.19 | 37.3% | 41.3% |
| LM-GLASS-2PK (B0SYNTH904) | 40 | 479.60 | 288.00 | 21.10 (2 refunds) | 224.00 | -53.50 | -1.34 | -11.2% | 11.6% at list price |
| LM-SHARP-1 (B0SYNTH905) | 9 | 179.91 | 64.80 | 0.00 | missing | at most 115.11 | | at most 64.0% (before COGS) | missing |

Notes:

- LM-BOARD-M: price minus fees and costs gives 41.0%. Eight of 50 boards came back and cannot be resold; that cost 175.92 in the window and pulls the real break-even to 26.9%. The 30% target is above it.
- LM-GLASS-2PK: the $3.00 coupon leaves 11.99 per unit. After 1.80 commission, 5.40 FBA, 5.10 COGS, and 0.50 inbound, each sale loses 0.81 before refunds. At list price without the coupon it would keep 1.74 per unit (11.6%).

## 4. Profit After Ads Table

| SKU | Ad spend | Ad sales | Ad ACoS | Clicks / orders | TACoS | Profit after ads | Margin after ads | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| LM-BOARD-L | 395.00 | 1,609.54 | 24.5% | 355 / 44 | 15.7% | 669.50 | 26.6% | `profitable` |
| LM-BOARD-M | 218.40 | 574.77 | 38.0% | 300 / 23 | 17.5% | 117.68 | 9.4% | `ads_above_break_even` (depends on SB split) |
| LM-BOARD-XL-END | 264.00 | 479.84 | 55.0% | 400 / 16 | 40.0% | -17.81 | -2.7% | `launch_hold` |
| LM-GLASS-2PK | 96.00 | 167.86 | 57.2% | 160 / 14 | 20.0% | -149.50 | -31.2% | `losing_before_ads` |
| LM-SHARP-1 | 38.50 | 39.98 | 96.3% | 22 / 2 (low sample) | 21.4% | missing | missing | `NEEDS_DATA` |

- LM-BOARD-M: both SP campaigns run at 38% ACoS (C-9002 38.4%, C-9003 37.7%), above the 26.9% break-even on 300 clicks and 23 orders. Against break-even, the ad-credited sales lost 63.80 (218.40 - 26.9% x 574.77). Organic sales keep the SKU positive.
- LM-BOARD-XL-END: 55.0% is inside the 60% launch stop-loss. The loss of 17.81 is the launch cost so far.

## 5. Unallocated And Below-The-Line Costs

- SB `C-9010`, 120.00, advertises B0SYNTH901 and B0SYNTH902, no split. With all of it: LM-BOARD-L 549.50 (still `profitable`); LM-BOARD-M -2.32 (would be `losing_after_ads`). LM-BOARD-M's verdict depends on this split.
- Below the line: storage -58.40, subscription -39.99, reimbursement +18.40 = -79.99.
- Account roll-up for the four SKUs with costs: profit after SP ads 619.87; SB -120.00 gives 499.87; below the line -79.99 gives 419.88. This is before overheads and income tax, and is not net profit. LM-SHARP-1 is left out: 76.61 before COGS (115.11 - 38.50), listed separately until its costs arrive.

## 6. Planning Rows

| Row | SKU | Verdict | Action | Status | Reason | Route to | What unblocks |
|---|---|---|---|---|---|---|---|
| P-01 | LM-BOARD-L | `profitable` | `keep` / `route_bid_check` | `PLANNING_ONLY` | Ad ACoS 24.5% under the 30% target and 42.3% break-even on 44 ad orders. Bid-up candidates exist. | `amazon-revenue-per-click-bid-check` with 42.3% as the ceiling | Bid check's budget and inventory gates |
| P-02 | LM-BOARD-M | `ads_above_break_even` | `review_target_acos` | `PLANNING_ONLY` | The 30% target is above the 26.9% break-even, so it loses money on every ad sale at target. | Owner | Owner sets a target at or below 26.9% |
| P-03 | LM-BOARD-M | `ads_above_break_even` | `route_bid_check` | `PLANNING_ONLY` | Ad ACoS 38.0% on 300 clicks and 23 orders, above 26.9%. | `amazon-revenue-per-click-bid-check` with the owner's new target | P-02 |
| P-04 | LM-BOARD-M | `ads_above_break_even` | `investigate` | `PLANNING_ONLY` | 8 refunds on 50 units (16%) cost 175.92; break-even 26.9% vs 41.0% without them. Reviews mention warping. | Owner (product, listing) | Return reasons report |
| P-05 | LM-BOARD-XL-END | `launch_hold` | `launch_hold` | `PLANNING_ONLY` | 55.0% inside the 60% stop-loss; -17.81 after ads. | None until 2026-12-30 (day 90) | From 2026-12-30 judge against the 37.3% break-even |
| P-06 | LM-GLASS-2PK | `losing_before_ads` | `fix_unit_economics` | `PLANNING_ONLY` | Loses 1.34 per unit before ads with the $3.00 coupon; ads add 96.00 of loss. Not an ads problem. | Owner (coupon, price, COGS, fees); ad spend to `amazon-budget-reallocation-planner` or `amazon-wasted-spend-triage` | Owner decision on the coupon |
| P-07 | LM-SHARP-1 | `NEEDS_DATA` | `get_costs` | `NEEDS_DATA` | No COGS or inbound. 22 clicks and 2 orders on ads is below the sample gate anyway. | Owner | Landed COGS and inbound per unit |
| P-08 | LM-BOARD-M, LM-BOARD-L | n/a | `investigate` | `NEEDS_DATA` | SB `C-9010` 120.00 not split; it decides whether LM-BOARD-M is profitable after ads. | Next pull | SB purchased product report for the same dates |

Nothing here changes bids, budgets, prices, or coupons. Each change goes through the skill or owner listed, with its own approval, preflight, readback, and monitoring.

## 7. Missing Data / Next Pulls

1. SB purchased product report for 2026-10-29 to 2026-11-26 (decides LM-BOARD-M).
2. LM-SHARP-1 landed COGS and inbound per unit.
3. Return reasons for LM-BOARD-M.
4. Storage fee report by SKU, if the owner wants storage allocated.
