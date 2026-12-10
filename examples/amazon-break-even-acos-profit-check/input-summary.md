# Input Summary

All data is synthetic. The brand `Larchmere`, the SKUs, the ASINs `B0SYNTH901` to `B0SYNTH905`, and the order IDs are invented.

## Scope

- Account `example_us`, US marketplace, USD. FBA only.
- Window 2026-10-29 to 2026-11-26: settlements `31029000101` (10-29 to 11-12) and `31029000102` (11-12 to 11-26). Pulled 2026-12-01, so ad sales are settled. The window ends on Thanksgiving, before Black Friday.
- Target ACoS 30% for every SKU. `LM-BOARD-XL-END` (B0SYNTH903) is a launch: started 2026-10-01, stop-loss ACoS 60%.
- `LM-GLASS-2PK` (B0SYNTH904) runs a $3.00 coupon for the whole window.
- Returned units are not resold.

## Available Data

- `settlement-v2.tsv`: 1,057 line rows plus one total row per settlement, trimmed to the columns the skill uses. Orders, refunds, taxes, fees, a promotion, storage, subscription, a reimbursement, and one `Cost of Advertising` line.
- `advertising-report.csv`: SP advertised product rows per campaign and SKU, plus SB campaign `C-9010` with no per-ASIN split.
- `unit-costs.csv`: landed COGS and inbound per unit. `LM-SHARP-1` (B0SYNTH905) has no costs.
- `account-context.json`: roles, coupon, return policy, missing reports.

## Derived Values

Settlement reconciliation (both settlements): product sales 5,088.07; tax rows net 0.00; Amazon fees -1,829.70; refunds -284.99; storage -58.40; subscription -39.99; reimbursement +18.40; Cost of Advertising -700.00. Total 2,193.39 = 1,357.56 + 835.83.

| SKU | ASIN | Units | Refunds | Product sales | Fees | Net refund cost | COGS + inbound | Contribution before ads | Per unit | Break-even ACoS | Naive break-even |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| LM-BOARD-L | B0SYNTH901 | 72 | 2 | 2,519.28 | 817.20 | 61.58 | 576.00 | 1,064.50 | 14.78 | 42.3% | 44.7% |
| LM-BOARD-M | B0SYNTH902 | 50 | 8 | 1,249.50 | 437.50 | 175.92 | 300.00 | 336.08 | 6.72 | 26.9% | 41.0% |
| LM-BOARD-XL-END | B0SYNTH903 | 22 | 1 | 659.78 | 222.20 | 26.39 | 165.00 | 246.19 | 11.19 | 37.3% | 41.3% |
| LM-GLASS-2PK | B0SYNTH904 | 40 | 2 | 479.60 | 288.00 | 21.10 | 224.00 | -53.50 | -1.34 | -11.2% | 11.6% (list price, no coupon) |
| LM-SHARP-1 | B0SYNTH905 | 9 | 0 | 179.91 | 64.80 | 0.00 | missing | at most 115.11 | | at most 64.0% | missing |

| SKU | Ad spend | Ad sales | Ad ACoS | Clicks / orders | TACoS | Profit after ads | Margin after ads |
|---|---:|---:|---:|---:|---:|---:|---:|
| LM-BOARD-L | 395.00 | 1,609.54 | 24.5% | 355 / 44 | 15.7% | 669.50 | 26.6% |
| LM-BOARD-M | 218.40 | 574.77 | 38.0% | 300 / 23 | 17.5% | 117.68 | 9.4% |
| LM-BOARD-XL-END | 264.00 | 479.84 | 55.0% | 400 / 16 | 40.0% | -17.81 | -2.7% |
| LM-GLASS-2PK | 96.00 | 167.86 | 57.2% | 160 / 14 | 20.0% | -149.50 | -31.2% |
| LM-SHARP-1 | 38.50 | 39.98 | 96.3% | 22 / 2 | 21.4% | missing | missing |

SB `C-9010`: 120.00 spend, 690.00 sales, 150 clicks, 24 orders, not split by ASIN (advertises B0SYNTH901 and B0SYNTH902).
