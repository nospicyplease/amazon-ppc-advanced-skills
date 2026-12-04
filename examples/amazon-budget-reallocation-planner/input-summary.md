# Input Summary

All data is synthetic. The brand `Kestrelware`, the ASINs `B0SYNTH101` to `B0SYNTH104`, and the competitor `Rivalco` are invented.

## Scope

- Account `example_us`, US marketplace, USD.
- Sponsored Products only.
- Window: 2026-10-30 to 2026-11-28 (30 complete days). Pulled 2026-12-02; the last 3 days are excluded for attribution lag.
- Constraint: sum of daily budgets stays at or below $535.00, and expected real spend does not rise.
- Goal: fund budget-capped winners without cutting brand defense or the dutch oven launch, and without funding an ASIN that is about to stock out.

## Available Data

- Campaign report: 10 campaigns with role, ACoS tolerance, daily budget, average and peak daily spend, utilization, days out of budget, average out-of-budget hours, clicks, spend, orders, sales. Total spend $13,863.00.
- Inventory: units available, average daily units across all channels, inbound, and lead time per ASIN. `B0SYNTH104` inventory is missing on purpose.
- Wasted-spend triage rows: three pending negatives in `C-2003` with $390.00 true waste, one pending bid-down in `C-2007`.
- Account context: target ACoS 25%, price and margin per ASIN, branded terms, own ASINs, launch date, objective, stop-loss ACoS 70%, and launch daily budget cap $90.

## Derived Values

| Campaign | Budget | Avg spend | Utilization | OOB days / hours | ACoS | Orders | Headroom estimate |
|---|---:|---:|---:|---|---:|---:|---:|
| C-2001 SP-SKILLET10-EXACT | 60 | 59.20 | 98.7% | 26 / 7.5 | 20.0% | 197 | 26.91 |
| C-2002 SP-SKILLET10-BROAD | 80 | 41.00 | 51.2% | 0 / 0 | 31.1% | 88 | 0 |
| C-2003 SP-SKILLET10-AUTO | 70 | 68.00 | 97.1% | 22 / 3.0 | 45.8% | 99 | 9.71 |
| C-2004 SP-SKILLET12-EXACT | 50 | 50.00 | 100% | 29 / 9.0 | 17.0% | 147 | 30.00 |
| C-2005 SP-BRAND-DEFENSE | 40 | 22.00 | 55.0% | 0 / 0 | 9.0% | 163 | 0 |
| C-2006 SP-DUTCHOVEN-LAUNCH | 90 | 82.80 | 92.0% | 6 / 1.5 | 57.5% | 48 | 5.52 |
| C-2007 SP-CONQUEST-RIVALCO | 45 | 44.50 | 98.9% | 27 / 6.0 | 74.2% | 40 | 14.83 |
| C-2008 SP-SCRUBBER-EXACT | 25 | 25.00 | 100% | 30 / 10.0 | 15.0% | 333 | 17.86 |
| C-2009 SP-SKILLET10-PT | 35 | 33.60 | 96.0% | 24 / 5.0 | 22.0% | 102 | 8.84 |
| C-2010 SP-SKILLET12-AUTO | 40 | 36.00 | 90.0% | 15 / 2.0 | 32.7% | 55 | 3.27 |

| ASIN | Break-even ACoS | Days of supply | Gate `max(45, lead time + 14)` | Gate now |
|---|---:|---:|---:|---|
| B0SYNTH101 skillet 10 in | 38% | 75.0 | 59 | pass |
| B0SYNTH102 skillet 12 in | 40% | 18.0 | 59 | fail (600 inbound, not received) |
| B0SYNTH103 dutch oven (launch) | 42% | 120.0 | 74 | pass |
| B0SYNTH104 scrubber | 50% | missing | 45 (lead time missing) | unknown |

## Missing Data

- Inventory and lead time for `B0SYNTH104`.
- Placement report and hourly spend (which hours are missed).
- Business report / total sales (no TACoS).
- Organic rank (the launch objective is a rank objective).
- Change history.

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- Campaign roles and the launch details come from the user and are treated as authoritative.
- Inbound stock counts only once received.
