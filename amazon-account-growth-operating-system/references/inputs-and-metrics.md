# Inputs, Metrics, And BSR Rules

Part of the Amazon account growth operating system skill. Read it when checking inputs or computing metrics.

## Required Inputs

For a full-confidence operating plan, gather or infer these fields. If unavailable, continue with lower confidence and state the limitation:

- Upstream performance-drop findings: declining ASINs/campaigns/keywords/search terms, sales drops, spend increases, ACoS/TACoS increases, ROAS/CTR/CVR declines, CPC increases, BSR deterioration, inventory, Featured Offer / Buy Box, pricing, review/rating, listing, budget, placement, targeting, root-cause, severity, and confidence.
- Upstream growth-opportunity findings: ASINs with growth potential, profitable campaigns, profitable search terms, harvest candidates, improving BSR, strong CVR with low impressions, budget-capped winners, underfunded ASINs, good-BSR products with low ad support, product-target opportunities, rank-growth opportunities, priority, and confidence.
- Account context: marketplace, brand/profile, parent/child ASINs, product titles, category, target goal, analysis window, comparison period, and ad type scope.
- Unit economics and readiness: price, COGS or margin, target ACoS, stock, Featured Offer / Buy Box, reviews, rating, listing readiness, and suppression risk.
- Performance data: sessions, unit session percentage, CVR, ordered units/revenue, organic sales, ad sales, total sales, spend, ACoS, ROAS, TACoS, CTR, CPC, impressions, clicks, orders, campaign/search-term/targeting/placement reports, and budget usage.
- Rank data: BSR category/history and organic keyword rank where available.

## Optional Inputs

Use these inputs when available to improve confidence and prioritization:

- Competitor price, BSR, coupon/deal, review, rating, stock, ad visibility, and category-demand context.
- Placement reports, impression share, budget lost impression share, portfolio budgets, budget rules, and bid/placement history.
- Search term purchased-ASIN data, product targeting performance, brand vs non-brand segmentation, and defensive vs conquesting segmentation.
- Previous account actions, campaign launches, bid/budget changes, negatives, listing changes, price changes, deals, coupons, variation changes, and inventory events.
- Business constraints such as monthly spend target, cash position, launch deadlines, margin floors, stock arrival dates, or brand-defense priorities.

Handle missing data explicitly:

- Missing margin: avoid firm profitability claims; use ACoS/ROAS as efficiency proxies.
- Missing total sales: avoid TACoS and ad-dependency conclusions.
- Missing BSR: do not make rank-growth claims; provide ads/retail actions only.
- Missing inventory or Featured Offer / Buy Box: do not assume scale readiness.
- Missing comparison period: avoid trend claims; rank current signals by strength.
- Missing search term detail: avoid precise negative, harvest, or query-quality claims.

## Metrics And Formulas

- CTR = clicks / impressions.
- CPC = spend / clicks.
- CVR = orders / clicks.
- ACoS = ad spend / ad-attributed sales.
- ROAS = ad-attributed sales / ad spend.
- TACoS = ad spend / total sales.
- BSR improvement percentage = (previous BSR - current BSR) / previous BSR.
- BSR decline percentage = (current BSR - previous BSR) / previous BSR.

Treat lower BSR as better. Moving from BSR 10,000 to BSR 5,000 is improvement; moving from BSR 5,000 to BSR 10,000 is decline.

Use ACoS only with margin context when possible. Low ACoS is not automatically good if sales volume, TACoS, BSR, incrementality, or margin do not support scale.

## BSR Rules

- Treat BSR as a category-relative velocity signal, not as standalone proof of growth quality.
- Do not compare BSR across unrelated categories as if ranks are equivalent.
- Do not claim ads caused BSR movement unless event timing, control changes, total sales, organic sales, and alternative explanations support it.
- Describe ad-to-BSR links as correlation or hypothesis unless evidence is strong.
- Flag likely meaningful BSR movement when direction is sustained, category is stable, sales/orders moved coherently, and the movement is large relative to normal volatility.
- Flag noisy BSR movement when sample size is small, category is volatile, stock/Featured Offer / Buy Box changed, reporting is sparse, or competitor/category context is missing.
