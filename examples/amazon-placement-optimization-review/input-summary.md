# Input Summary

All data is synthetic. The brand `Quillbrook` and the ASINs `B0SYNTH301` to `B0SYNTH303` are invented.

## Scope

- Account `example_us`, US marketplace, USD.
- Sponsored Products only.
- Window: 2026-10-27 to 2026-11-25 (30 complete days). Pulled 2026-12-06. The window ends before Thanksgiving and Black Friday to Cyber Monday on purpose, and every day is after 2026-08-10, so off-Amazon placements apply to every campaign.
- Target ACoS 30%.
- Goal: check placement modifiers per campaign, decide the off-Amazon setting per campaign, and test the plan to raise Top of Search on the grinder rank campaign.

## Available Data

- Placement report: 5 campaigns, 19 campaign-placement rows. Total spend $2,658.00, sales $8,180.00, ACoS 32.5%, 2,173 clicks, 174 orders. Off Amazon rows: 153 clicks, $115.00 spend (4.3% of spend), 3 orders, $180.00 sales.
- Account context: target ACoS, price, margin, days of supply, and lead time per ASIN; per campaign: role, bidding strategy, placement modifiers, off-Amazon setting, days out of budget; for C-4002 the rank keyword, 60% stop-loss, and reason.
- Labels in the export: "Top of search (first page)", "Rest of search", "Product pages", "Off Amazon". All map directly.

## Derived Values

Affordable CPC uses the 30% target, except C-4002 (rank push), which uses its 60% stop-loss. Break-even ACoS: kettle 45%, grinder 40%, filters 50%.

| Campaign | Placement | Modifier | Clicks | Orders | CVR | Avg CPC | RPC | Affordable CPC | Break-even CPC | CPC vs affordable |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C-4001 kettle exact (scale, down only) | Top of Search | 30% | 300 | 45 | 15.0% | 1.30 | 6.00 | 1.80 | 2.70 | 0.72 |
| C-4001 | Rest of Search | 0% | 200 | 12 | 6.0% | 0.90 | 2.40 | 0.72 | 1.08 | 1.25 |
| C-4001 | Product Pages | 0% | 60 | 2 | 3.3% | 0.70 | 1.33 | 0.40 | 0.60 | 1.75 |
| C-4001 | Off Amazon | n/a | 90 | 0 | 0.0% | 0.80 | 0.00 | n/a | n/a | n/a |
| C-4002 grinder rank (rank push, up and down) | Top of Search | 150% | 400 | 20 | 5.0% | 2.50 | 3.00 | 1.80 (0.90 at 30%) | 1.20 | 1.39 (2.78 at 30%) |
| C-4002 | Rest of Search | 0% | 150 | 15 | 10.0% | 1.00 | 6.00 | 3.60 (1.80 at 30%) | 2.40 | 0.28 (0.56 at 30%) |
| C-4002 | Product Pages | 0% | 50 | 3 | 6.0% | 0.80 | 3.60 | 2.16 (1.08 at 30%) | 1.44 | 0.37 (0.74 at 30%) |
| C-4002 | Off Amazon | n/a | 40 | 3 | 7.5% | 0.75 | 4.50 | 2.70 (1.35 at 30%) | 1.80 | 0.28 (0.56 at 30%) |
| C-4003 grinder product targets (scale, fixed) | Top of Search | 0% | 45 | 5 | 11.1% | 0.80 | 6.67 | 2.00 | 2.67 | 0.40 |
| C-4003 | Rest of Search | 0% | 80 | 6 | 7.5% | 0.80 | 4.50 | 1.35 | 1.80 | 0.59 |
| C-4003 | Product Pages | 60% | 350 | 14 | 4.0% | 1.20 | 2.40 | 0.72 | 0.96 | 1.67 |
| C-4003 | Off Amazon | n/a | no row | | | | | | | |
| C-4004 filters auto (discovery, down only) | Top of Search | 0% | 20 | 1 | 5.0% | 0.60 | 0.75 | 0.23 | 0.38 | 2.67 |
| C-4004 | Rest of Search | 0% | 25 | 2 | 8.0% | 0.40 | 1.20 | 0.36 | 0.60 | 1.11 |
| C-4004 | Product Pages | 0% | 30 | 1 | 3.3% | 0.30 | 0.50 | 0.15 | 0.25 | 2.00 |
| C-4004 | Off Amazon | n/a | 8 | 0 | 0.0% | 0.50 | 0.00 | n/a | n/a | n/a |
| C-4005 kettle brand (brand defense, fixed) | Top of Search | 50% | 250 | 40 | 16.0% | 0.60 | 6.40 | 1.92 | 2.88 | 0.31 |
| C-4005 | Rest of Search | 0% | 40 | 4 | 10.0% | 0.70 | 4.00 | 1.20 | 1.80 | 0.58 |
| C-4005 | Product Pages | 0% | 20 | 1 | 5.0% | 0.60 | 2.00 | 0.60 | 0.90 | 1.00 |
| C-4005 | Off Amazon | n/a | 15 | 0 | 0.0% | 0.60 | 0.00 | n/a | n/a | n/a |

Campaign on-Amazon CVR: C-4001 10.5% (59 orders / 560 clicks), C-4002 6.3% (38 / 600), C-4003 5.3% (25 / 475).

Off-Amazon zero-order gates for C-4001: baseline CVR 10.5% (kettle, non-brand on-Amazon) gives a click gate of `max(20, ceil(3 / 0.105)) = 29`; 90 clicks pass. Target CPA is $40.00 x 30% = $12.00, so the spend gate is $18.00; $72.00 passes.

Increase gates: kettle 75 days of supply against a gate of 45 (passes); grinder 50 days against `max(45, 40 + 14) = 54` (fails); C-4001 out of budget 3 of 30 days, C-4002 4 of 30.

## Missing Data

- Keyword-level bids (needed for any base-bid change on C-4001 Rest of Search).
- Organic rank for "burr coffee grinder".
- Change history (recent modifier or strategy edits).
- Business report / total sales (no TACoS).

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- Roles, the rank-push reason, and the stop-loss come from the user and are treated as authoritative.
- The dynamic up-and-down limits (up to 100% on Top of Search, 50% elsewhere) are taken from Amazon's dynamic bidding help.
