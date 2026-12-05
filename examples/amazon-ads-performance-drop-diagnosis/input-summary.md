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

- Campaign report by day, campaign, budget, spend, impressions, clicks, orders, sales, ACoS, ROAS, CPC, CTR, and CVR.
- Placement report for Top of Search, Rest of Search, and Product Pages.
- Search term report for the top 200 search terms by spend.
- Daily BSR for both child ASINs in the same category.
- Business Reports by child ASIN: sessions, unit session percentage, ordered units, and ordered revenue.
- Change notes:
  - April 30: exact campaign budgets reduced from 90 to 55 and 80 to 50.
  - May 2: Top of Search modifier reduced from 80% to 25% on one exact campaign.
  - May 5: coupon expired.

## Missing Data

- Competitor price, coupon, and BSR movement.
- Full bid-change history by keyword.
- Purchased-product report.
- Exact inventory history by day; current days of supply is available.
- Margin by child ASIN; target ACoS is available.

## Assumptions

- Same-day reporting is not used. Data was pulled May 18, so the current window ends at T-4 and its orders and sales have settled.
- BSR category did not change.
- No known suppression, stockout, or Featured Offer / Buy Box loss was reported.
