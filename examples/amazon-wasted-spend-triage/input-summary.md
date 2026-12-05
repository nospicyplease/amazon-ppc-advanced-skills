# Input Summary

All data is synthetic. The brand `Terrafold`, the ASINs `B0SYNTH001` and `B0SYNTH002`, the competitor `Rivalco`, and competitor ASINs `B0COMPET01` and `B0COMPET07` are invented.

## Scope

- Account `example_us`, US marketplace, USD.
- Sponsored Products only.
- Window: 2026-10-30 to 2026-11-28 (30 complete days). Pulled 2026-12-02; the last 3 days are excluded for attribution lag.
- Goal: find true wasted spend without cutting brand defense, own-ASIN defense, the cork mat launch, or declared conquest spend.

## Available Data

- Search term report: 20 rows with campaign, ad group, targeting ID, match type, search term, advertised ASIN, impressions, clicks, spend, orders, sales. Total spend $1,174.60, sales $2,190.00, 51 orders.
- Targeting report: 12 keywords and product targets with IDs, state, current bid, and totals that reconcile with the search term report. One current bid (`KW-1201-02`) is missing on purpose.
- Campaign structure: 7 campaigns, 9 ad groups, advertised ASIN, strategic role (`brand_defense`, `launch`, `conquest` with 60% ACoS tolerance, `discovery_source`), and tags.
- Current negatives: 3 rows.
- Account context: target ACoS 25%, price and margin per ASIN, branded terms, own ASINs, launch date, launch objective, launch stop-loss ACoS 60%, launch daily budget cap, inventory days of supply.

## Derived Values

| Value | B0SYNTH001 (Classic) | B0SYNTH002 (Cork, launch) |
|---|---|---|
| Price | $40.00 | $55.00 |
| Break-even ACoS (margin before ads) | 35% | 40% |
| Target CPA (price x 25%) | $10.00 | $13.75 |
| Baseline CVR (ASIN, all SP campaigns) | 41 / 753 = 5.44% | 10 / 185 = 5.41% |
| Click gate `max(20, ceil(3 / CVR))` | 56 clicks | 56 clicks |
| Click gate for clearly irrelevant terms `max(20, ceil(2 / CVR))` | 37 clicks | 37 clicks |
| Spend gate (1.5x target CPA) | $15.00 | $20.63 |
| Pause gate (2x target CPA) | $20.00 | $27.50 |

## Missing Data

- Purchased-product report.
- Placement report.
- Business report / total sales (no TACoS).
- Organic rank (the launch objective is a rank objective).
- Change history.

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- Branded terms, own ASINs, and the launch tag come from the user and are treated as authoritative.
- The Classic mat is a standard 72-inch mat; the brand sells no accessories (straps, bags, towels, blocks).
