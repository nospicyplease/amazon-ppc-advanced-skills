# Input Summary

## Scope

- Marketplace: US.
- Products: parent ASIN `PARENT-ALPHA`, child ASINs `CHILD-A1` and `CHILD-A2`.
- Ad type: Sponsored Products only.
- Current window: May 1-14, 2026.
- Baseline window: April 17-30, 2026.
- Currency: USD.
- Timezone: account timezone, assumed Pacific Time.

## Available Data

Two window-total CSVs in `sample-data/`, one row per entity per window:

- `campaign-performance.csv`: for three campaigns, spend, sales, orders, ACoS, daily budget, Top of Search modifier, and budget status (capped or not) per window. Budgets moved from 90 to 55 (`111111111111`) and 80 to 50 (`222222222222`); the Top of Search modifier on `111111111111` moved from 80% to 25%.
- `business-bsr-readiness.csv`: for `CHILD-A1` and `CHILD-A2`, total ordered units, total revenue, average BSR, Featured Offer win rate, days of supply (A1 45 then 41, A2 32 then 30), target ACoS, and coupon status (active, then expired May 5).

## Missing Data

- Daily campaign data; impressions, clicks, CPC, CTR, and CVR are not in the export.
- Placement report and search term report.
- Daily BSR; only window averages are available.
- Sessions and unit session percentage.
- Dated change notes for the budget and Top of Search changes; only the before and after values are known, not the dates.
- Replenishment lead time.
- Competitor price, coupon, and BSR movement.
- Full bid-change history by keyword.
- Purchased-product report.
- Exact inventory history by day; days of supply per window is available.
- Margin by child ASIN; target ACoS is available.

## Assumptions

- Same-day reporting is not used. Data was pulled May 18, so the current window ends at T-4 and its orders and sales have settled.
- BSR category did not change.
- No known suppression, stockout, or Featured Offer / Buy Box loss was reported.
