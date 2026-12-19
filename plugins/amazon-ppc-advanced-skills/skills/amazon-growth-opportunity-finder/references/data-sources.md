# Inputs, Data Sources, And Metrics

Part of the Amazon growth opportunity finder skill. Read it when mapping the user's exports, joining reports, or computing metrics.

## Inputs

Accept any combination of:

- Account/product context: marketplace, brand, parent ASINs, child ASINs, titles, category, subcategory, price, ASP, COGS, referral/FBA fees, promo/coupon cost, return allowance, gross margin, contribution margin, inventory, days of supply, Featured Offer/Buy Box, review count, star rating, delivery promise, suppression status, variation structure.
- Retail and sales data: sessions, unit session percentage, ordered units, ordered revenue, organic sales, ad-attributed sales, total sales, return/defect signals, Voice of Customer signals.
- Ads data: SP/SB/SD campaign, ad group, keyword, product target, search term, match type, targeting, campaign, placement, advertised product, purchased product, impression share, lost impression share, budget usage, new-to-brand where available.
- Metrics: impressions, clicks, spend, CPC, CTR, orders, CVR, CPA, ACoS, ROAS, TACoS, budget usage, lost impression share due to budget or rank.
- Rank data: BSR history by ASIN, BSR category, organic keyword rank, competitor BSR, competitor price, competitor deals, competitor stock, competitor review/rating movement.
- Time context: current period, prior comparison period, known events such as price changes, coupons/deals, inventory gaps, Featured Offer loss, listing changes, review changes, variation changes, campaign/bid/budget changes, or seasonality.

If a core field is missing:

- Missing margin/economics: avoid firm profitability claims; use ACoS/ROAS/CPA as efficiency proxies only.
- Missing total sales: avoid TACoS, incrementality, and ad-dependency conclusions.
- Missing BSR/category: provide ads-only opportunities and list BSR as needed data.
- Missing ads: provide BSR/retail opportunities and list ads as needed data.
- Missing inventory/Featured Offer: do not assume scale readiness; mark retail-readiness confidence lower.
- Missing search term/targeting data: avoid exact harvesting, negatives, or target-level conclusions.
- Missing comparison period: avoid trend claims; rank current-period opportunities by current signal strength and confidence.

## Data Source Map And Joins

Build a source map before analysis. State which reports are available, their date ranges, attribution scope, and grain.

| Analysis Question | Primary Source | Grain | Required Join Keys |
|---|---|---|---|
| Which search terms convert? | Search term report | date x campaign x ad group x search term x match type | marketplace, date, campaign ID/name, ad group ID/name, search term, keyword/target where available |
| Which keywords or targets work? | Targeting report | date x campaign x ad group x keyword/target | marketplace, date, campaign ID/name, ad group ID/name, keyword ID/target ID, match type |
| Which campaigns are capped or inefficient? | Campaign report | date x campaign x ad type | marketplace, date, campaign ID/name, ad type, budget, status |
| Which placements deserve modifiers? | Placement report | date x campaign x placement | marketplace, date, campaign ID/name, placement |
| Which advertised ASINs can scale? | Advertising product report | date x advertised ASIN x campaign/ad group | marketplace, date, advertised ASIN, campaign ID/name, ad group ID/name |
| Which purchased ASINs are receiving demand? | Purchased product report | date x purchased ASIN x campaign/ad group/search term | marketplace, date, purchased ASIN, advertised ASIN where available, campaign/ad group |
| Which products have retail conversion strength? | Business Reports / retail sales | date x ASIN | marketplace, date, child ASIN, parent ASIN, sessions, ordered units, revenue |
| Which products can physically scale? | Inventory / FBA / offer data | date x ASIN | marketplace, date, child ASIN, SKU/FNSKU where available, inventory, days of supply |
| Which products are eligible to scale? | Featured Offer / Buy Box, price, reviews, listing quality | date x ASIN | marketplace, date, child ASIN, offer status, price, rating, reviews |
| Is BSR movement meaningful? | BSR history and category data | date x ASIN x BSR category | marketplace, date, child ASIN, parent ASIN, BSR category |
| Is rank growth organic? | Organic keyword rank and total sales | date x ASIN x keyword | marketplace, date, ASIN, keyword, total sales, organic rank |
| Is spend incremental? | Ads + total sales + traffic segmentation | date x ASIN/campaign/term | marketplace, date, ASIN, campaign, branded/non-branded, paid sales, total sales, TACoS |

Minimum join keys to preserve where available: marketplace, date, campaign ID, ad group ID, keyword ID, target ID, search term, match type, advertised ASIN, purchased ASIN, parent ASIN, child ASIN, SKU, category/subcategory, BSR category.

## Metrics And Formulas

- CTR = clicks / impressions.
- CPC = spend / clicks.
- CVR = orders / clicks.
- CPA = spend / orders.
- ACoS = ad spend / ad-attributed sales.
- ROAS = ad-attributed sales / ad spend.
- TACoS = ad spend / total sales.
- Unit session percentage = ordered units / sessions.
- Contribution per unit before ads = selling price - COGS - referral fees - fulfillment fees - promo/coupon cost - return allowance - other variable costs.
- Contribution margin percentage = contribution per unit before ads / selling price.
- Breakeven ACoS = contribution margin percentage, if ad-attributed revenue is a reasonable proxy for selling price.
- Target ACoS = business-defined fraction of breakeven ACoS based on profit, growth, ranking, or launch goal.
- Breakeven CPA = contribution per unit before ads.
- Target CPA = target ACoS x average selling price.
- BSR improvement percentage = (previous BSR - current BSR) / previous BSR.
- BSR decline percentage = (current BSR - previous BSR) / previous BSR.

Explain BSR direction clearly: moving from BSR 10,000 to BSR 5,000 is an improvement; moving from BSR 5,000 to BSR 10,000 is a decline.
