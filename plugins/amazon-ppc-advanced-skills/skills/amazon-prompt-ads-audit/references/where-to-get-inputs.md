# Where To Get Each Input

Shared guide for every skill in this repository. The canonical copy is `shared/where-to-get-inputs.md`; each skill carries a copy at `references/where-to-get-inputs.md`. Edit the canonical copy, then run `make sync-shared`.

Menu names change. If a path below does not match the console, say what you need (report type, columns, dates) and let the user find it. Amazon is moving sponsored ads reports from the legacy report pages to unified reporting (no new legacy reports from 17 December 2026, legacy pages deleted 31 January 2027); column names can differ between the two.

| Input | Where it comes from |
|---|---|
| Search term, targeting, campaign, placement, advertised product, purchased product, Prompts (US) reports | Amazon Ads console, sponsored ads reports: create a report, pick the ad type and report type, set the date range, download CSV or XLSX. |
| Current bids, budgets, states, placement bid adjustments, bidding strategy, off-Amazon setting, negatives, entity IDs | Bulk sheet: Campaign manager, Bulk operations, create a spreadsheet for download. Download a fresh one on the day of the review. |
| Out-of-budget status and budget recommendations | Campaign manager campaign list. Reports do not include out-of-budget hours; without them, use budget utilization (spend / budget) and say so. |
| Change history | Campaign manager, open the campaign, History tab; or the user's own change log. |
| Total sales, sessions, unit session percentage (for TACoS and conversion) | Seller Central, Reports, Business Reports, Detail Page Sales and Traffic by Child Item. |
| Inventory and days of supply | Seller Central FBA Inventory page or the Restock Inventory report; for merchant-fulfilled stock, the user's own numbers. |
| Featured Offer (Buy Box), price, rating, reviews, listing status | Product detail page and Seller Central Manage All Inventory; price history from the user's records or a price tracker. |
| BSR history | Product detail page for today; history from the user's records or a third-party tracker. |
| Top-of-search impression share | Sponsored Products targeting report column, per keyword; Campaign manager campaign list column, per campaign. |
| Settlement report (fees, refunds, promotions, payouts) | Seller Central, Payments, All Statements: download the Flat File V2 for each whole settlement period. A Date Range transaction report from the Payments Reports Repository works as a fallback. |
| Delivery promise checks (ours and the organic top 10) | Search results checked with a delivery ZIP code set, on dated days: by hand in a browser, a rank tracker, or a search results API. Record date, time, ZIP code, keyword, ASIN, and the promise shown. Not in any Amazon Ads report. |
| Keyword rank (organic and sponsored) | A rank tracker export or dated manual checks. Not in any Amazon Ads report; never estimate it. |
| Search query share (optional) | Brand Analytics, Search Query Performance (brand-registered sellers only). |
| Unit costs (COGS, inbound shipping), margin, target ACoS, branded terms, own ASINs, launch dates, campaign roles | The user. Ask; never assume. |
