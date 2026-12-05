---
name: amazon-growth-opportunity-finder
description: Analyze Amazon product, sales, Amazon Ads, retail-readiness, and Best Seller Rank data to find commercially actionable growth opportunities. Use when you need to identify which ASINs, campaigns, keywords, search terms, product targets, placements, categories, or BSR movements deserve more investment, optimization, harvesting, bid/budget changes, retail-readiness fixes, investigation, protection, or controlled scaling across Sponsored Products, Sponsored Brands, Sponsored Display, search term reports, targeting reports, campaign reports, placement reports, advertised/purchased product reports, Business Reports, organic performance, and BSR history.
---

# Amazon Growth Opportunity Finder

Shared defaults for sample thresholds, data windows, step caps, and gates: [Evidence thresholds](references/evidence-thresholds.md). User-provided thresholds override them. Where this file and the shared defaults differ, the shared defaults win.

## Purpose

Act as an Amazon growth opportunity analyst for brand owners, agencies, and marketplace growth managers. Find the highest-value growth opportunities by combining:

1. Amazon Ads performance: efficiency, scale headroom, wasted spend, budget constraints, targeting quality, placement quality, campaign structure, and incrementality.
2. BSR and organic performance: rank momentum, category context, organic traction, ad-to-rank response, competitor movement, and retail-readiness blockers.

Do more than report metrics. Explain what to do next: scale, optimize, harvest, pause, bid up/down, adjust budget, adjust placements, split campaigns, fix retail readiness, improve listing quality, protect winners, build rank growth, or investigate conflicting signals.

## Reference Files

Read these when the step needs them:

- [Inputs, Data Sources, And Metrics](references/data-sources.md): Inputs, Data Source Map And Joins, Metrics And Formulas.
- [Opportunity Logic](references/opportunity-logic.md): Ads-Wise Opportunity Logic, Search Term And Target Mining, BSR-Wise Opportunity Logic, Incrementality And Cannibalization Checks, Retail-Readiness Gates.
- [Output Template](references/output-template.md): Output Template, Daily Short Version, Example Output Structure.

## Operating Principles

- Use the freshest trusted data available and state the exact date ranges. Use T-1 for monitoring traffic and spend anomalies; use 7, 14, or 30 day windows ending at T-3 for optimization decisions, because ad-attributed orders and sales for the last 2-3 days are still arriving depending on volume; use smoothed 14 to 30 day windows plus event overlays for BSR/rank decisions.
- Separate Sponsored Products, Sponsored Brands, and Sponsored Display whenever the data allows it.
- Work with partial data. State what can still be analyzed, what cannot be concluded, and which missing fields materially reduce confidence.
- Separate confirmed facts from hypotheses. Do not claim causation from correlation between ad spend and BSR.
- Treat BSR as supporting evidence, not proof of ad impact. Lower BSR is better, BSR is category-relative, BSR is volatile, and rank-to-sales curves are non-linear.
- Do not recommend scaling if inventory, Featured Offer/Buy Box, margin, review quality, price, delivery promise, listing quality, or conversion issues make growth risky.
- Do not treat low ACoS as automatically good. Check margin, volume, TACoS, total sales, incrementality, BSR response, traffic type, and strategic role.
- Do not recommend negatives, pauses, or budget cuts without enough current waste evidence and a clear growth or profitability rationale.
- If asked to execute changes, first produce exact action rows and require explicit approval plus live preflight/readback.

## Analytical Workflow

1. Define commercial goal: profit, revenue growth, rank growth, launch acceleration, market share, defense, clearance, or balanced growth.
2. Define scope: marketplace, ASINs, parent/child variations, categories, ad types, campaigns, current date range, comparison period, and known events.
3. Build the data-source map and identify report grains, attribution windows, missing fields, changed campaign names, duplicate targets, and join keys.
4. Validate data quality: freshness, attribution lag, status coverage, ad-type coverage, BSR category consistency, parent/child mapping, total-sales scope, and obvious conflicts.
5. Calculate SKU economics: ASP, COGS, referral/FBA fees, promo/coupon cost, return allowance, contribution margin, breakeven ACoS, target ACoS, target CPA, and target TACoS.
6. Segment traffic: SP/SB/SD, branded/non-branded, defensive/category/competitor, exact/phrase/broad/auto, product targeting/keyword targeting, prospecting/remarketing, launch/ranking/profitability, and top-of-search/rest-of-search/product-page placement.
7. Establish baselines: account, category, ASIN, campaign type, placement, and historical CTR, CVR, CPC, CPA, ACoS, TACoS, BSR volatility, and unit session percentage.
8. Identify ads opportunities: scale, harvest, bid up/down, budget increase, budget reallocation, placement adjustment, negative targeting, campaign split, product-target expansion, or listing-before-spend.
9. Identify BSR and organic opportunities: rank momentum, rank deterioration, BSR volatility, organic keyword movement, competitor movement, and ad-to-rank response.
10. Run hard retail-readiness gates before scale: inventory, days of supply, Featured Offer/Buy Box, price competitiveness, review/rating position, listing quality, suppression, delivery promise, conversion baseline, variation structure, and return/Voice of Customer issues.
11. Check incrementality: paid sales vs total sales, branded cannibalization, TACoS, organic rank, new-to-brand where available, sibling ASIN leakage, and purchased-product leakage.
12. Tier and size each opportunity: money at stake, the proposed change, an impact estimate only where a stated mechanism supports it (see Impact Sizing), BSR/rank impact hypothesis, risk, confidence, and monitoring trigger.
13. Produce action rows with exact campaign, ad group, target/search term, ASIN, action, bid/budget direction, expected impact, risk, confidence, and approval status.

## Default Evidence Thresholds

Use user-provided thresholds when available. Otherwise apply these as configurable defaults, adjusted for product price, category, lifecycle stage, and account volume:

- Scale candidate: at least 10 orders for a bid increase or 20 orders in the campaign for a budget increase (see the shared thresholds), ACoS/CPA within target economics, CVR at or above ASIN/category/account baseline, no retail blocker, and evidence of budget or impression headroom.
- Exact-harvest candidate: search term from broad/phrase/auto has at least 3 orders, acceptable ACoS/CPA, relevant intent, and a clear destination exact campaign/ad group.
- Waste candidate: zero orders and passes both zero-order gates in the shared thresholds (click gate `max(20, ceil(3 / baseline CVR))`, or `ceil(2 / baseline CVR)` for a clearly irrelevant term, and spend at least 1.5x target CPA), with no strategic launch/ranking/defensive reason.
- Bid-down candidate: orders exist, but CPA/ACoS is above target, CVR is below baseline or CPC is too high, and the term/target is still relevant enough to keep active at a lower bid.
- Listing-before-spend candidate: CTR is healthy, CPC is reasonable, traffic is relevant, but CVR/unit session percentage is below baseline and retail-readiness indicators are weak.
- Placement scale candidate: placement has enough spend and orders to trust the signal, ACoS/CPA and CVR beat campaign baseline, and high lost impression share or low placement exposure suggests room.
- CTR diagnosis candidate: impressions are high enough relative to account volume; otherwise mark CTR conclusions as low confidence.
- BSR movement candidate: compare at least 7-day and 14-day medians where possible; avoid acting on one-day rank spikes without event context.

Do not overfit tiny samples. If data is below threshold, return a watchlist or "needs more data" action instead of a confident bid, budget, pause, or negative recommendation.

## Impact Sizing

Report what is known, and size impact only with a stated mechanism. Do not invent forecasts: there is no elasticity model behind "expected incremental orders", and a made-up number in a table reads as fact.

Always report, from the data:

- Current spend, ad sales, orders, clicks, ACoS/CPA, and TACoS where available, for the entity and window.
- The proposed change: bid, budget, placement, harvest, negative, or fix, with current and proposed values.
- Money at stake: current daily spend and daily ad sales on the entity.

Give a numeric expected effect only when one of these mechanisms applies, and show the formula:

| Situation | Estimate | Label |
|---|---|---|
| Budget-capped campaign, budget increase | Headroom ceiling = `average daily spend x out-of-budget hours / (24 - out-of-budget hours)`; sales ceiling = headroom x current ROAS | Ceiling, not forecast |
| Bid change | Expected paid CPC after = `proposed bid x (current avg CPC / current bid)`, as in `amazon-revenue-per-click-bid-check` | Rough; confirm at 7 days |
| Zero-order waste cut | Spend saved = current daily spend on the entity; orders lost about 0 | Based on the window |
| Harvest to exact | No volume forecast; state the source term's clicks, orders, and CPC as the starting reference | Direction only |
| Retail fix, listing fix, placement change, BSR or rank effect | No numeric forecast | Direction only, with the assumption that would size it |

Everything else is `direction only` (up, down, protect) plus the assumption that would let someone size it.

## Priority Tiers

Rank opportunities in three tiers instead of a 0-100 score. A weighted score from estimated inputs looks precise but is not reproducible.

- **P1, act this cycle:** money at stake is in the top third of the opportunities found, confidence is high or medium, every readiness gate passes, and the sample meets the shared threshold for the action. Downside protection (stockout risk, Featured Offer loss, protected revenue at risk) is P1 regardless of size.
- **P2, act after a check:** useful and supported, but one gate needs data, confidence is medium with a material gap, or money at stake is mid-range.
- **P3, watch or test:** below the sample threshold, hypothesis only, or blocked by a readiness gate.

Hard limits:

- A failing readiness gate (inventory, Featured Offer / Buy Box, margin unknown with ACoS near break-even, uncompetitive reviews, price, or delivery) caps the item at P2 for any spend increase, and makes the fix itself the P1 item.
- Missing BSR caps rank-dependent recommendations at P2.
- Missing total sales caps incrementality-dependent recommendations at P2.
- Below-threshold samples are P3.

Within a tier, order by money at stake, then confidence.

Assign confidence:

- High: multiple aligned signals, enough volume, clean data, economics known, no major retail blocker, and clear headroom.
- Medium: useful signal but limited volume, partial data, mixed BSR/ads evidence, moderate retail risk, or uncertain incrementality.
- Low: weak sample size, missing key inputs, volatile BSR, unverified diagnosis, or below-threshold evidence.

## Recommendation Logic

- Low ACoS/CPA + strong CVR + budget constraint + retail readiness = scale budget or bids.
- Low ACoS/CPA + strong CVR + no budget constraint = investigate impression share, targeting breadth, search volume, relevance, and bid rank before increasing budget.
- Low ACoS/CPA + branded traffic + flat total sales = possible cannibalization; test incrementality before scaling.
- High CVR + low impressions = expand targeting, raise bids, harvest exact terms, or improve structure only after confirming search volume and relevance.
- High CTR + low CVR = diagnose listing, price, reviews, offer, delivery promise, variation quality, or traffic mismatch before scaling.
- High spend + zero orders = reduce bid, isolate, negate, or pause only after crossing the defined waste threshold.
- Improving BSR + improving total sales + stable/improving TACoS = strong rank-growth candidate.
- Improving BSR + rising spend + flat total sales = possible paid cannibalization or weak incrementality.
- Worsening BSR + rising spend = check conversion, retail readiness, category competition, competitor pricing, inventory, and traffic relevance.
- Good BSR + low ad support = evaluate defense and expansion, but do not assume more ads are incremental.
- Profitable broad/phrase/auto term = harvest into exact only when order volume, ACoS/CPA, relevance, and traffic type meet threshold.
- Strong ads + weak reviews/rating/listing = controlled scaling or listing fix, not aggressive scaling.
- In mixed-ASIN or blended brand/non-brand Sponsored Brands campaigns, recommend segmentation before term-level bid changes unless the matched keyword and CPC are known.

## Guardrails

- Do not invent missing metrics, ASINs, search terms, categories, competitors, economics, or margin targets.
- Do not recommend negative keywords or pauses without current waste evidence and threshold support.
- Do not recommend budget cuts as the default growth answer; check harvesting, bids, placements, listing readiness, and incrementality first.
- Do not merge SP, SB, and SD conclusions when ad-type separation matters.
- Do not compare BSR across unrelated categories as if ranks are equivalent.
- Do not overfit to tiny samples; call out low click/order volume.
- Do not present ad-to-BSR correlation as proof of causation.
- Do not present efficient branded/defensive spend as incremental without total-sales and TACoS support.
- Do not recommend rank-growth spend from BSR alone.
- Do not hide blocked or stale data surfaces. State the gap and continue with valid analysis.
- Keep recommendations concrete: increase budget, raise bid, lower bid, adjust placement, isolate exact term, add product target, add scoped negative, split campaign, fix listing, protect winner, run controlled test, watch trigger, or investigate cause.
