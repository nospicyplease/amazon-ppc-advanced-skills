# Input Summary

## Scope

- Marketplace: DE.
- Brand: anonymized home organization brand.
- Time window: last 14 complete days versus prior 14 days, with 30-day context.
- Ad type scope: Sponsored Products.
- Goal: protect revenue and recover profitable growth.

## Available Upstream Findings

- Drop diagnosis (DE Sponsored Products, last 14 complete days versus prior 14 days):
  - Campaign `SP-DE-ORG-01-EXACT` (`777777777777`): revenue and BSR worsened after a budget cut and coupon expiry. Confidence medium, gate directional.
- Growth opportunity finder:
  - Campaign `SP-DE-ORG-03-EXACT` (`999999999999`) is profitable but budget-capped.
  - ASIN `DE-ORG-02` has strong BSR momentum but only 18 days of supply.

## Available Action Candidates

- `account-action-candidates.csv` lists four candidates: budget restoration for `777777777777`, a controlled budget increase for `999999999999`, scale support for `DE-ORG-02`, and a negative phrase for `term-unmapped-01`, a possible defensive zero-order term with no spend or click data.

## Missing Data

- Competitor price movement and full bid history (named by the drop diagnosis).
- No raw campaign, search term, placement, inventory, margin, or target ACoS data is supplied; only the upstream findings and action candidates.

## Assumptions

- Same-day data is excluded.
- Budget changes require approval.
- Any negative keyword recommendation must preserve brand defense and rank-defense traffic.
