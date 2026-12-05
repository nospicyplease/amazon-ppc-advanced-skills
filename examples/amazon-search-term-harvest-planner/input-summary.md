# Input Summary

## Scope

- Marketplace: US.
- Ad type: Sponsored Products.
- Current window: last 30 complete days.
- Goal: profitable search-term harvesting with safe routing.

## Available Data

- Search term report (`search-term-report.csv`) with ad type, campaign and ad group IDs and names, targeting, match type, search term, advertised product label, spend, sales, orders, ACoS, traffic role, lifecycle stage, planned destination campaign and ad group, and destination budget status.
- Keyword and negative map (`existing-keywords-negatives.csv`) with existing exact keywords, current negatives, destination campaigns, states, and budget status.
- Traffic-role and lifecycle-stage labels for brand defense, own-ASIN/substitute ambiguity, competitor conquest, launch/rank, irrelevant query family, and category generic terms.
- Rocketcart live context (`rocketcart-live-context.json`) with profile, recent drift on `kw-100` and `neg-201`, live blockers for H-001 and H-002, and product context (inventory status, Featured Offer status, BSR movement, competitor signal) for two synthetic ASINs.

## Missing Data

- Impressions, clicks, CPC, CTR, and CVR. The zero-order click gate cannot be checked.
- Price, target ACoS, target CPA, and margin. The spend gate cannot be checked.
- Keyword bids and a full keyword map; only the rows above are listed.
- A map from advertised product labels (`US-DELTA-01` to `US-DELTA-03`) to ASINs, and inventory in days of supply.
- Purchased-product report and organic keyword rank.
- Destination campaign for row 444 (`substitute asin b0example`). That CSV row has 16 of 18 fields, so its column alignment is unreliable.

## Assumptions

- Same-day data is excluded.
- Terms with fewer than 3 orders are not harvest-ready.
- Source negatives require routing or waste evidence.
- Negative phrase is allowed only for clearly irrelevant query families.
- No row is `APPROVAL_READY` unless exact IDs, current/proposed values, duplicate checks, current negative checks, destination feasibility, preflight, readback, approval text, and monitoring criteria are present.
- In Rocketcart MCP mode, `APPROVAL_READY` still does not execute anything; execution needs a separate explicit approval naming exact row IDs, followed by live preflight and readback.
