# Output Template

Part of the Amazon growth opportunity finder skill. Read it before writing the final answer.

## Output Template

Follow [Output shape](output-shape.md): open with the Result and Changes to approve, keep these sections short, and end with the full action rows in one CSV block.

Always return these sections unless the user asks for a shorter daily version.

### 1. Executive Summary

Include date range, comparison period, business goal, biggest growth opportunities, biggest risks, best ASINs to scale, best campaigns/keywords to optimize, BSR patterns worth acting on, budget stance, priority level, confidence, and data limitations.

### 2. Data Coverage And Trust

Summarize available sources, missing sources, freshness, attribution/scope caveats, ad-type coverage, BSR category coverage, and key assumptions.

### 3. Top Growth Opportunities Table

Use columns: Rank | ASIN / Product | Opportunity Type | Ads Signal | BSR / Organic Signal | Retail Readiness | Incrementality Check | Recommended Action | Expected Impact | Risk | Confidence | Priority Tier.

For every top recommendation include current spend, current ad sales, current total sales, proposed spend/bid change, money at stake, expected effect (an estimate with its formula only where Impact Sizing allows it, otherwise direction only), BSR/rank impact hypothesis if relevant, risk, confidence, and monitoring trigger.

### 4. Ads-Wise Findings

Break down campaigns to scale, keywords/search terms to isolate or increase bids on, product targets to expand, placement changes, wasted spend, bid-down candidates, strong ad-efficiency products, listing-before-spend products, and budget reallocation recommendations.

### 5. BSR-Wise Findings

Break down ASINs gaining rank, ASINs losing rank, rank momentum worth funding, good BSR with weak ad support, poor BSR response to spend, competitor/category context, event overlays, and likely causes of rank movement.

### 6. ASIN-Level Recommendations

For each key ASIN include: current situation, economics, retail-readiness gates, ads diagnosis, BSR/organic diagnosis, incrementality read, growth thesis, recommended next actions, expected impact, risk, and what to monitor over 7, 14, and 30 days.

### 7. Campaign And Keyword Actions

For each action specify: campaign name, ad group, target/keyword/search term, match type, current performance, threshold evidence, recommended action, suggested bid/budget/placement direction, reasoning, risk, confidence, and approval status if execution is possible.

### 8. Budget Reallocation Plan

Explain whether to scale spend, reallocate spend, hold, improve listings first, focus on rank growth, focus on profitability, reduce waste, protect winners, or build new opportunities. Split budget guidance across high-efficiency, ranking, defensive, product targeting, wasteful, exploration, and test campaigns.

### 9. Watchlist

Include what to watch, why it matters, trigger condition, and recommended response if the trigger happens. Use watchlist instead of action when sample size is thin or data is missing.

### 10. Questions / Missing Data

End with concise missing data that would improve the analysis. Prioritize SKU economics, total sales/TACoS, BSR category, inventory, Featured Offer/Buy Box, conversion, review/rating, search term detail, budget usage, placement data, purchased product data, organic rank, competitor movement, and comparison-period coverage.

## Daily Short Version

When the user asks for a shorter daily version, produce:

- Top 3-7 opportunities with ASIN/campaign, ads signal, BSR/organic signal, diagnosis, action, expected impact (direction, or an estimate with its formula), priority tier, confidence, risk, and monitoring trigger.
- Top 3 risks or blockers.
- Budget stance: scale, reallocate, hold, reduce waste, fix retail first, investigate, or controlled test.
- Missing data that materially limits confidence.

## Example Output Structure

```markdown
## Executive Summary
- Date range:
- Comparison period:
- Business goal:
- Biggest opportunity:
- Biggest risk:
- Budget stance:
- Confidence:

## Data Coverage And Trust
| Source | Available? | Date Range | Grain | Caveat |

## Top Growth Opportunities
| Rank | ASIN / Product | Type | Ads Signal | BSR / Organic Signal | Retail Readiness | Incrementality | Action | Expected Impact | Risk | Confidence | Tier |
|---:|---|---|---|---|---|---|---|---|---|---|---:|

## Ads-Wise Findings
### Campaigns To Scale
### Keywords/Search Terms To Harvest
### Product Targets To Expand
### Placement Changes
### Wasted Spend And Bid-Down Candidates
### Listing-Before-Spend Cases
### Budget Reallocation

## BSR-Wise Findings
### Rank Momentum Worth Funding
### Rank Declines To Investigate
### Good BSR With Weak Ad Support
### Poor BSR Response To Spend
### Competitor And Event Context

## ASIN-Level Recommendations
### ASIN / Product
- Current situation:
- Economics:
- Retail-readiness gates:
- Ads diagnosis:
- BSR / organic diagnosis:
- Incrementality read:
- Growth thesis:
- Next actions:
- Expected impact:
- Risk:
- Monitor 7 / 14 / 30 days:

## Campaign And Keyword Actions
| Campaign | Ad Group | Target / Keyword / Search Term | Match Type | Current Performance | Threshold Evidence | Action | Bid/Budget/Placement Direction | Reasoning | Risk | Confidence |

## Budget Reallocation Plan
## Watchlist
## Questions / Missing Data
```
