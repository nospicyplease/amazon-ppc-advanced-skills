# Input Summary

## Scope

- Marketplace: UK.
- Brand: anonymized kitchen accessories brand.
- Ad types: Sponsored Products and Sponsored Brands available; Sponsored Products is most complete.
- Current window: last 30 complete days.
- Goal: balanced profitable growth.

## Available Data

- Campaign summary (`campaign-opportunities.csv`): spend, sales, orders, ACoS, budget, budget status, and a one-word placement signal per campaign. No full placement report.
- Search term summary (`search-term-opportunities.csv`): spend, sales, orders, ACoS, and whether an exact keyword already exists.
- ASIN readiness (`asin-readiness.csv`): price, margin percentage (missing for `UK-GAMMA-03`), target ACoS, days of inventory, Featured Offer win rate, review count, rating, 30-day average BSR, BSR change percentage, and 30-day total sales.

## Missing Data

- Prior-period comparison window; only the 30-day BSR change percentage hints at trend.
- Placement, targeting, advertised-product, and purchased-product reports.
- Business Reports (sessions, unit session percentage) and full BSR history.
- Impressions, clicks, CPC, and CVR.
- Supplier lead time, so the inventory gate uses its 45-day floor.
- Organic keyword rank, coupon status, delivery promise, and competitor ad visibility.
- New-to-brand metrics and a branded/non-branded split for Sponsored Brands.
- Return-rate data.

## Assumptions

- Same-day data is excluded.
- Currency is GBP.
- Search terms below the shared minimums (3 orders for a small step, 10 orders for a bid increase) are watch or controlled test.
- Any spend increase needs days of supply at or above `max(45, lead time + 14)`. Lead time is unknown, so 45 days is the floor; `UK-GAMMA-02` (12 days) and `UK-GAMMA-03` (42 days) fail it.
