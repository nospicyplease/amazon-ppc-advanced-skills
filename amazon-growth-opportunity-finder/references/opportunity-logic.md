# Opportunity Logic

Part of the Amazon growth opportunity finder skill. Read it when classifying ads, search term, target, and BSR opportunities.

## Ads-Wise Opportunity Logic

Look for scalable winners only when all are true:

- Target/search term/campaign has enough clicks, spend, and orders to trust the signal.
- ACoS or CPA is within the ASIN's target economics.
- CVR is at or above relevant ASIN/category/account baseline.
- Traffic type is understood: branded, non-branded, defensive, competitor, category, or remarketing.
- There is clear headroom: budget constraint, high lost impression share due to budget or rank, low impression share on a strategic term, low bid position, narrow match coverage, or underfunded exact/product targeting.
- Retail readiness is acceptable: inventory, Featured Offer/Buy Box, price, reviews, rating, listing quality, delivery promise, and conversion do not block scale.
- Total sales, TACoS, organic rank, or new-to-brand data suggest spend is not merely cannibalizing existing demand.

Look for ads risks and inefficiencies only when evidence is sufficient:

- Spend exceeds the defined no-order threshold based on target CPA and expected CVR.
- Clicks are high enough to judge poor conversion.
- Search term or product target is irrelevant, structurally mismatched, or outside the campaign's goal.
- ACoS/CPA is above target and not justified by launch, rank, defense, or strategic market-share goals.
- Poor terms consume budget needed by proven winners.
- Branded/non-branded, defensive/category, or ranking/profitability traffic is mixed in a way that hides decisions.

Recommended actions must be specific: increase budget, increase bid, decrease bid, adjust placement modifier, harvest into exact, add product target, add negative keyword/product target, split branded/non-branded, split ranking/profit campaigns, fix listing before scaling, hold for more data, or investigate conflicting signals.

## Search Term And Target Mining

Classify each meaningful search term or product target as one of:

- Scale candidate: efficient, enough orders, relevant, enough headroom, retail-ready.
- Exact-harvest candidate: profitable term inside broad/phrase/auto with enough orders and clear intent.
- Product-target expansion candidate: ASIN target converts profitably and can support dedicated targeting or bid increases.
- Bid-down candidate: relevant but inefficient above target economics.
- Negative candidate: irrelevant or wasteful after crossing the waste threshold.
- Listing relevance issue: high CTR but weak CVR, or many clicks on seemingly relevant traffic with poor retail readiness.
- Brand-defense term: branded or own-ASIN defensive traffic; evaluate incrementality before scaling.
- Competitor-conquesting term: competitor traffic; judge by strategic role, CPC, CVR, and contribution economics.
- Research-only term: promising but below sample threshold.

For exact harvesting, specify source campaign/ad group, search term, destination campaign/ad group, match type, suggested starting bid direction, and whether negatives are needed in the source campaign. Add negatives only with current waste or routing evidence.

## BSR-Wise Opportunity Logic

Use BSR as a supporting rank and velocity signal, not proof of ad impact. For every BSR movement, check:

- Current BSR, prior BSR, absolute change, percent change, log-rank change when useful, 7-day median, and 14-day median.
- BSR category and whether the category changed.
- Ordered units, total sales, organic sales if available, sessions, CVR/unit session percentage, and TACoS.
- Organic keyword rank movement for priority search terms.
- Competitor BSR, price, deals, inventory, and review/rating movement where available.
- Internal events: price changes, coupons, deals, stockouts, Featured Offer loss, review changes, listing changes, parent/child variation changes, and ad budget/bid changes.

Look for BSR-based growth:

- Improving 7/14-day BSR momentum supported by unit velocity, total sales, conversion, retail readiness, and/or organic keyword rank.
- Improving BSR with efficient ads and stable or improving TACoS.
- BSR improvement despite low ad spend, treated as an organic-traction hypothesis that still needs event and competitor checks.
- Good BSR with low ad support, treated as a defense/expansion hypothesis that requires incrementality checks before more spend.
- Products outperforming sibling variations after controlling for price, reviews, inventory, and traffic.
- ASINs near meaningful category rank breakpoints only when rank-to-sales or competitor velocity evidence suggests a realistic unit lift.

Look for BSR risks:

- BSR deterioration despite rising ad spend.
- BSR deterioration despite stable sales, suggesting category growth, competitor movement, or BSR-category effects.
- Sharp BSR declines after inventory gaps, Featured Offer loss, price increases, review drops, listing changes, or ad cuts.
- High ad dependency where BSR improves only with heavy spend and TACoS worsens.
- Strong ad sales but flat or worsening BSR, suggesting limited organic impact, wrong traffic, or category pressure.
- High BSR volatility that may indicate seasonality, stock instability, category shifts, or inconsistent demand.

Do not recommend rank-growth spend from BSR alone.

## Incrementality And Cannibalization Checks

Before scaling efficient campaigns, check whether the campaign likely creates incremental growth:

- Split branded vs non-branded, own-ASIN defensive vs competitor/category, and ranking vs profitability traffic.
- Compare paid sales, total sales, organic sales, TACoS, and organic keyword rank over the same window.
- Check whether paid sales are rising while total sales are flat or declining.
- Check whether branded/defensive spend is buying sales the ASIN would likely receive organically.
- Use new-to-brand metrics for SB/SD where available.
- Check purchased-product leakage: ads for one ASIN may sell a different ASIN.
- Check sibling ASIN cannibalization within parent variations.
- Check whether BSR or organic rank improves with controlled spend increases or only with heavy TACoS pressure.

If incrementality is unclear, recommend a controlled test, budget hold, or reallocation experiment instead of aggressive scaling.

## Retail-Readiness Gates

Before any scale or rank-growth recommendation, check:

- Inventory and days of supply can support the expected incremental demand.
- Featured Offer/Buy Box is active and stable.
- Price is competitive for the target query/category and not undermined by recent price increases.
- Review count and star rating are not materially weaker than key competitors on the target SERP.
- CVR/unit session percentage is at or above relevant baseline, or the action is explicitly a listing-fix action.
- Listing is not suppressed and has acceptable title, main image, bullets, A+ Content, video where relevant, and variation structure.
- Delivery promise is competitive.
- No major return-rate, defect, or Voice of Customer issue blocks scaling.
- Parent-child variation structure is clean and not hiding weak child performance.

If a gate fails, cap the priority tier, lower confidence, and recommend the retail fix before spend growth.
