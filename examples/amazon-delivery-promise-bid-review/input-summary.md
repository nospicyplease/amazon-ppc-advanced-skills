# Input Summary

All data is synthetic. The brand `Fernhollow` and the ASINs `B0SYNTH501` to `B0SYNTH504` are invented.

## Scope

- Account `example_us`, US marketplace, USD.
- Sponsored Products only.
- Ad window: 2026-10-11 to 2026-11-09 (30 complete days). Pulled 2026-11-12, so the window ends at T-3. No peak event and no price change in the window.
- Target ACoS 30%.
- Goal: decide per keyword whether delivery speed is a reason to change the bid, and answer whether the cot ad can be switched off on the West Coast.

## Available Data

- Delivery checks: 190 rows from the operator's rank tracker. Five check days (2026-10-20, 10-27, 11-03, 11-06, 11-09) at 10:00 local time, six ZIP codes in six regions (10001, 30301, 60601, 75201, 90001, 98101), seven keywords. Each row has our promise in days and the median of the other organic top 10 results, with 7 or 8 competitor promises read. The keyword "beach chair" was checked in two ZIP codes only.
- Keyword report: 7 keywords in 5 campaigns. Total spend $1,403.00, sales $7,398.00, ACoS 19.0%, 1,680 clicks, 147 orders.
- Account context: target ACoS; price, break-even ACoS, fulfilment, days of supply, and lead time per ASIN; role and days out of budget per campaign.

Latest checks are 2026-11-03, 11-06, and 11-09 (the 7 days ending on the most recent check). Earlier checks are 2026-10-20 and 10-27.

A second file, `sample-data/edge-cases/delivery-checks-edge.csv`, holds six keywords with uneven data (an unstable position, a change on the competitors' side, a product not found in some ZIP codes, a region that is slower but still ahead, a move on the last check day only, and a change that settled 14 days ago). Its expected results are in `sample-data/edge-cases/README.md`. The prompt in this pack does not use it.

## Derived Values

Delivery position on the latest checks:

| ASIN | Keyword | Our median days | Field median days | Faster / level / slower ZIP codes | Slowest ZIP | Position | Earlier median days | Change | Change first seen |
|---|---|---:|---:|---|---|---|---:|---|---|
| B0SYNTH501 chair | camp chair | 2 | 5 | 6 / 0 / 0 | none | `advantage` | 2 | `stable` | n/a |
| B0SYNTH501 chair | beach chair | 2 | 4 | 2 ZIP codes only | n/a | `NEEDS_DATA` | 2 | n/a | n/a |
| B0SYNTH502 table | folding camp table | 9 | 4 | 0 / 0 / 6 | all at 9 | `disadvantage` | 3 | `worsened` (6 days) | 2026-11-03 (last fast check 10-27) |
| B0SYNTH502 table | fernhollow camp table | 9 | 5 | 0 / 0 / 6 | all at 9 | `disadvantage` | 3 | `worsened` (6 days) | 2026-11-03 |
| B0SYNTH503 lantern | camping lantern | 2 | 4 | 6 / 0 / 0 | none | `advantage` | 6 | `improved` (4 days) | 2026-11-03 (last slow check 10-27) |
| B0SYNTH503 lantern | led camping lantern | 2 | 4 | 6 / 0 / 0 | none | `advantage` | 6 | `improved` (4 days) | 2026-11-03 |
| B0SYNTH504 cot | camp cot | 2 | 5 | 4 / 0 / 2 | 90001 and 98101 at 8 | `regional_gap` (6 days behind our median) | 2 | `stable` | n/a |

Settled days after the change, to the end of the ad window: 7 (2026-11-03 to 2026-11-09) for the table and the lantern. Fewer than 14, so the blended revenue per click still mostly reflects the old promise.

Keyword economics at the 30% target:

| Keyword | Bid | Clicks | Orders | CVR | Avg CPC | RPC | Affordable CPC | Break-even CPC | CPC vs affordable |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| K-5101 camp chair | 1.05 | 500 | 40 | 8.0% | 0.90 | 4.00 | 1.20 | 1.60 | 0.75 |
| K-5103 beach chair | 0.70 | 90 | 5 | 5.6% | 0.60 | 2.78 | 0.83 | 1.11 | 0.72 |
| K-5201 folding camp table | 1.20 | 300 | 18 | 6.0% | 1.10 | 3.60 | 1.08 | 1.62 | 1.02 |
| K-5202 fernhollow camp table | 0.60 | 150 | 30 | 20.0% | 0.40 | 12.00 | 3.60 | 5.40 | 0.11 |
| K-5301 camping lantern | 1.00 | 300 | 30 | 10.0% | 0.80 | 2.80 | 0.84 | 0.98 | 0.95 |
| K-5302 led camping lantern | 0.85 | 80 | 6 | 7.5% | 0.60 | 2.10 | 0.63 | 0.73 | 0.95 |
| K-5401 camp cot | 0.95 | 260 | 18 | 6.9% | 0.85 | 4.85 | 1.45 | 1.94 | 0.58 |

Increase gates: lantern 80 days of supply against a gate of `max(45, 30 + 14) = 45` (passes); C-5004 out of budget 3 of 30 days (passes).

## Missing Data

- Stock by region or fulfilment center for the cot.
- Daily keyword performance (needed to measure conversion on post-change days).
- Checks at a second time of day (order cutoff effect).
- Field promises for "beach chair" in four regions.
- Business report / total sales.

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- Roles, fulfilment dates, and the inbound date come from the user and are treated as authoritative.
- The rank tracker's promise is the standard delivery promise on the search page.
