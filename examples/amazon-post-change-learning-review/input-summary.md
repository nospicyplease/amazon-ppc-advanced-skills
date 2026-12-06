# Input Summary

All data is synthetic. The brand `Marrowfield` and the ASINs `B0SYNTH801` to `B0SYNTH803` are invented.

## Scope

- Account `example_us`, US marketplace, USD, Sponsored Products only.
- Pulled 2026-11-23. Orders and sales settled through 2026-11-20 (T-3); clicks and spend through 2026-11-22 (T-1).
- Target ACoS 25%. Break-even ACoS: shears 50%, kneeler 45%, nozzle 40%.
- Nine changes applied between 2026-10-28 and 2026-11-15. The change log is complete for the account since 2026-10-01, and there was no price, coupon, deal, listing, or stock change.
- Thanksgiving (2026-11-26) and Black Friday to Cyber Monday (2026-11-27 to 2026-11-30) are after the data ends, but inside the next read for CH-06.

## Available Data

- `change-log.csv`: change ID, source row, applied date, IDs, change type, before, approved, uncapped value, expected CPC after, rollback rule.
- `current-values.csv`: fresh bulk export on 2026-11-23 for readback.
- `daily-performance.csv`: 2026-10-06 to 2026-11-22, one row per day per tracked entity (keywords, the C-7003 campaign, the AG-7401 ad group and its blocked search term, the C-7005 Top of Search placement). Parent rows already include their children.
- `account-daily.csv`: account totals per day. Reviewed entities are about 19% of account spend, so account minus reviewed entities is a usable control.
- `account-context.json`: products, margins, roles, bidding strategies, events, and C-7008's campaign negatives.

## Derived Values

Windows are equal in length around the change day, which is excluded.

| Change | Entity | Type | Before > approved | Live | Windows (pre / post) | Clicks | Spend | Orders | Sales | CPC | ACoS |
|---|---|---|---|---|---|---|---|---|---|---|---|
| CH-01 | KW-7101 pruning shears | bid_decrease | 1.60 > 1.12 | 1.12 | 10-16..10-29 / 10-31..11-13 | 420 / 380 | 630.00 / 418.00 | 42 / 40 | 1260.00 / 1200.00 | 1.50 / 1.10 | 50.0% / 34.8% |
| CH-02 | KW-7201 garden kneeler | bid_increase | 0.80 > 0.96 | 0.96 | 10-16..10-29 / 10-31..11-13 | 300 / 360 | 225.00 / 324.00 | 36 / 38 | 1620.00 / 1710.00 | 0.75 / 0.90 | 13.9% / 18.9% |
| CH-03 | C-7003 budget | budget_increase | 30.00 > 39.00 | 39.00 | 10-20..11-02 / 11-04..11-17 | 580 / 702 | 420.06 / 550.42 | 100 / 115 | 2000.54 / 2294.29 | 0.72 / 0.78 | 21.0% / 24.0% |
| CH-04 | KW-7301 hose nozzle | bid_increase | 0.70 > 0.84 | 0.84 | 10-23..11-05 / 11-07..11-20 | 300 / 380 | 210.00 / 319.20 | 52 / 60 | 1040.00 / 1200.00 | 0.70 / 0.84 | 20.2% / 26.6% |
| CH-05 | NEG-7401 "electric hedge trimmer" in AG-7401 | add_negative_exact | none > enabled | enabled | 10-14..10-27 / 10-29..11-11 | AG 400 / 350; term 48 / 0 | AG 420.00 / 365.00; term 52.80 / 0.00 | AG 21 / 21 | AG 630.00 / 630.00 | | AG 66.7% / 57.9% |
| CH-06 | C-7005 Top of Search | modifier_decrease | 100% > 40% | 40% | 7-day: 11-05..11-11 / 11-13..11-19 | 210 / 170 | 420.00 / 238.00 | 14 / 11 | 630.00 / 495.00 | 2.00 / 1.40 | 66.7% / 48.1% |
| CH-07 | KW-7601 garden shears | bid_decrease | 1.20 > 0.96 | 1.20 | 10-19..11-01 / 11-03..11-16 | 224 / 220 | 257.60 / 253.00 | 14 / 14 | 420.00 / 420.00 | 1.15 / 1.15 | 61.3% / 60.2% |
| CH-08 | KW-7701 kneeling pad for gardening | bid_increase | 0.50 > 0.60 | 0.60 | 10-16..10-29 / 10-31..11-13 | 25 / 31 | 12.00 / 17.98 | 2 / 4 | 90.00 / 180.00 | 0.48 / 0.58 | 13.3% / 10.0% |
| CH-09 | KW-7801 garden kneeler seat (new) | harvest_exact | none > 0.85 | 0.85 enabled | post 11-16..11-22 | 0 impressions on all 7 days | | | | | |

Change percentages and noise:

- CH-01: spend per day -33.7% (click noise 5.1%), orders -4.8% (order noise 15.8%). 7-day CPC 1.10 against expected 1.05.
- CH-02: spend +44.0%, sales +5.6% (order noise 16.7%), incremental ACoS 99.00 / 90.00 = 110.0%.
- CH-03 alone: incremental ACoS 130.36 / 293.75 = 44.4%. CH-04 alone: 109.20 / 160.00 = 68.3%.
- Bundle C-7003, pre 10-20..11-02, post 11-07..11-20: spend 420.06 > 574.38 (+36.7%), sales 2000.54 > 2320.00 (+16.0%, order noise 10.0%), incremental ACoS 154.32 / 319.46 = 48.3%, above the nozzle's 40% break-even.
- CH-05: blocked term spend 0.00 after the change; ad group spend -13.1% (click noise 5.3%), orders 0.0%.
- CH-06: 3-day impressions per day -36%; 7-day CPC 1.40 equals expected 1.40; 7-day orders -21.4% (order noise 30.2%). Only 8 settled post days.
- Control (account minus reviewed entities): orders and sales per day within 2% in every window used.

## Missing Data

- Search term report for AG-7401 beyond the blocked term (covered converting terms).
- Organic rank and total sales (no TACoS).
- Out-of-budget hours for C-7003 after the budget change.

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- The change log is complete, so the C-7003 overlap is the only one.
