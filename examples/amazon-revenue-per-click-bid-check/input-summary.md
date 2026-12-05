# Input Summary

All data is synthetic. The brand `Fernhollow` and the ASINs `B0SYNTH201` to `B0SYNTH204` are invented.

## Scope

- Account `example_us`, US marketplace, USD.
- Sponsored Products only.
- Window: 2026-10-28 to 2026-11-26 (30 complete days). Pulled 2026-12-01. The window ends before Black Friday on purpose.
- Target ACoS 25%.
- Goal: find bids that pay more per click than the click earns, and proven keywords bid well below what they can afford.

## Available Data

- Targeting report: 10 keywords across 7 campaigns with current bid, impressions, clicks, spend, orders, and sales. Total spend $2,261.20, sales $8,946.00, ACoS 25.3%, 2,318 clicks, 301 orders.
- Account context: target ACoS, margin before ads per ASIN, days of supply, campaign roles, bidding strategy and top-of-search adjustment per campaign, days out of budget per campaign, the launch stop-loss, and the 24 oz price history with a post-change split.

## Derived Values

| Target | Match | Role | Clicks | Orders | RPC | Avg CPC | Bid | Affordable CPC (25%) | Break-even CPC | CPC vs affordable |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| K-01 insulated water bottle | exact | scale | 400 | 40 | 3.00 | 1.60 | 1.80 | 0.75 | 1.20 | 2.13 |
| K-02 water bottle 32 oz | exact | scale | 300 | 45 | 4.50 | 1.00 | 1.20 | 1.13 | 1.80 | 0.89 |
| K-03 insulated bottle with straw | phrase | discovery | 250 | 30 | 3.60 | 0.70 | 0.90 | 0.90 | 1.44 | 0.78 |
| K-04 stainless steel water bottle | broad | discovery | 18 | 1 | 1.67 | 0.90 | 1.00 | 0.42 | 0.67 | 2.16 |
| K-05 kids water bottle | broad | discovery | 120 | 0 | 0.00 | 0.80 | 0.85 | 0.00 | 0.00 | n/a |
| K-06 fernhollow | exact | brand defense | 500 | 100 | 6.00 | 0.50 | 0.70 | 1.50 | 2.40 | 0.33 |
| K-07 20 oz water bottle | exact | scale | 200 | 20 | 2.40 | 1.30 | 1.00 | 0.60 | 0.91 | 2.17 |
| K-08 insulated tumbler 30 oz | exact | launch | 150 | 12 | 2.80 | 1.40 | 1.50 | 0.70 (1.68 at 60% stop-loss) | 1.18 | 2.00 (0.83 vs stop-loss) |
| K-09 leakproof water bottle | exact | scale | 160 | 20 | 3.60 blended | 1.00 | 1.10 | 0.90 blended | 1.44 at old price | 1.11 blended |
| K-10 water bottle with handle | exact | scale | 220 | 33 | 4.50 | 0.70 | 0.80 | 1.13 | 1.80 | 0.62 |

Campaign context: `C-3006` (K-10) was out of budget 25 of 30 days. `C-3004` (K-07) uses dynamic up-and-down bidding with a +50% top-of-search adjustment, which is why its paid CPC ($1.30) is above its bid ($1.00).

K-09's 1.11 blended ratio alone would be just over the 1.10 band and read as a bid decrease; K-09 is held at `NEEDS_DATA` because of the price change, not because of the ratio.

K-09 after the price cut (2026-11-20 to 2026-11-26): 7 days, 28 clicks, 4 orders, $96.00 sales, RPC $3.43. At $24 the margin before ads is 25%, so break-even ACoS now equals the 25% target.

## Missing Data

- Placement report (needed to size the top-of-search effect on K-07).
- Search term report (which queries K-05 actually matched).
- Business report / total sales (no TACoS).
- Organic rank for the launch keyword.
- Change history (recent bid edits).

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- Campaign roles, the launch stop-loss, and the price history come from the user and are treated as authoritative.
- US Sponsored Products minimum bid is above zero; no proposed bid gets near it here.
