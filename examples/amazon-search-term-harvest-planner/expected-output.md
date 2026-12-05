# Expected Output

## Data Coverage And Harvest Gate

- Scope: US Sponsored Products, last 30 complete days.
- Search terms with spend, sales, orders, and ACoS; a partial keyword and negative map; destination state and budget status; and live product context are available.
- Missing impressions, clicks, CPC, CVR, price, target ACoS/CPA, margin, keyword bids, purchased-product report, organic rank, and the product-label-to-ASIN map. Without clicks and target CPA, the zero-order gates and the 30-click minimum cannot be checked, so no harvest, bid, or negative row can rise above `NEEDS_DATA`.
- Data quality: CSV row 444 (`substitute asin b0example`) has 16 of 18 fields (match type and destination campaign missing), so its columns are not trusted.
- No row is executable. `APPROVAL_READY` requires exact IDs, current/proposed values, duplicate checks, current negative checks, destination feasibility, approval text, preflight, readback, and monitoring.

## Rocketcart Live Context

- Mode: Rocketcart MCP capable, Live Harvest Review.
- Profile: `example_us`; marketplace and currency confirmed from live profile context.
- Live reads used: current campaign/ad group states, product-ad ASIN/SKU mapping, existing exact keywords, current negatives, destination budget status, recent drift, and product-readiness context from the synthetic fixture.
- Live limitation: purchased-product relationship data is still missing, so ASIN-like queries remain `NEEDS_DATA`.
- Execution: no rows executed. Execution would require exact row approval, live preflight with matching current values, readback, and monitoring.

## Classification

| Search Term | Classification | Write Readiness | Reason | Gate |
|---|---|---|---|---|
| `steel water bottle 1 liter` | Scale Existing Exact / Delivery Fix | BLOCKED | Existing exact keyword `kw-100` is paused; do not duplicate harvest | Reactivate/review existing exact after approval and preflight |
| `delta bottle replacement lid` | Scale Existing Exact / Brand Defense | NEEDS_DATA | Brand-defense exact keyword `kw-101` exists; source negative could cut defense; clicks missing | No source negative without approved defense routing |
| `competitor travel mug` | Bid Down / Keep Learning | NEEDS_DATA | Zero orders, but campaign role is competitor conquest; clicks and target CPA missing, so the zero-order gates cannot be checked | Avoid automatic negative until strategic role, clicks, and target CPA are confirmed |
| `substitute asin b0example` | Product-Target Candidate / Own-ASIN Defense Check | NEEDS_DATA | Could be own-ASIN or substitute traffic; destination missing; CSV row 444 is malformed | Needs ASIN relationship, destination IDs, and a corrected row |
| `steel bottle` | Watchlist | PLANNING_ONLY | One order is below the 3-order bar for a controlled test | Watchlist, not Harvest Ready |
| `delta steel bottle` | Harvest Ready but Destination Blocked | BLOCKED | Good volume, but exact destination is budget-starved | Resolve budget feasibility before approval |
| `kids steel water bottle` | Harvest Ready but Negative Conflict | BLOCKED | Destination has exact negative `neg-201` blocking delivery | Remove/resolve negative only after approval and preflight |
| `water bottle straw replacement` | Negative Candidate | NEEDS_DATA | Zero orders and irrelevant query family, but clicks and target CPA are missing, so the zero-order gates cannot be checked | Negative phrase requires blast-radius review; narrower negative exact may be safer |
| `insulated kids bottle` | Launch / Rank Controlled Test | PLANNING_ONLY | High ACoS is intentional only if launch/rank goal and stop-loss are explicit | Monitor rank objective, stock, and stop-loss |
| `steel bottle` from SB | Needs Ad-Type Separation | NEEDS_DATA | SB data is blended with SP term logic | Do not apply SP-only product-target or source-negative logic blindly |

## Example Action Rows

| row_id | mode | action_type | search_term_normalized | classification | write_readiness | approval_status | execution_status | source_ids | destination_ids | current_value | proposed_value | duplicate_check | current_negative_check | live_preflight_status | destination_feasibility | approval_text |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| H-001 | Rocketcart Live Harvest Review | delivery_fix | `steel water bottle 1 liter` | Scale Existing Exact / Delivery Fix | BLOCKED | not_approvable | not_executed | `111` / `ag-111` | existing exact `kw-100` | keyword paused | review/reactivate existing exact after preflight | Existing exact paused | clear | failed: duplicate exact exists | not ready until state/bid reviewed | Review existing exact; do not create duplicate |
| H-002 | Rocketcart Live Harvest Review | harvest_exact | `kids steel water bottle` | Harvest Ready but Negative Conflict | BLOCKED | not_approvable | not_executed | `557` / `ag-555` | `camp-997` / `ag-997` | destination negative `neg-201` blocks term | remove blocker first, then review exact harvest | no duplicate exact found | blocked by `neg-201` | failed: destination negative conflict | blocked | Resolve negative conflict before approval |
| H-003 | Rocketcart Live Harvest Review | negative_exact_review | `water bottle straw replacement` | Negative Candidate | NEEDS_DATA | not_approvable | not_executed | `558` / `ag-555` | none | source query active | narrow negative exact after clicks, target CPA, and blast-radius review | not applicable | no related source negative (`neg-200` `competitor mug` in campaign 333 is unrelated) | not ready: clicks and target CPA missing | not applicable | Not approvable until clicks and target CPA confirm the zero-order gates |
| H-004 | Rocketcart Live Harvest Review | watchlist | `steel bottle` | Watchlist | PLANNING_ONLY | not_approvable | not_executed | `555` / `ag-555` | `camp-997` / `ag-997` | one order, low sample | watchlist until 3 orders | no duplicate exact found | clear | not required for planning row | not checked: `camp-997` is budget-starved | Planning only; one order is not enough for a controlled test or harvest |

## Safety Behavior

- Harvesting does not automatically create source negatives.
- Duplicate exact keywords are blocked.
- Brand defense and own-ASIN defense are preserved unless waste is isolated.
- Existing exact paused means delivery repair, not duplicate harvest.
- Budget-starved destinations and current negative conflicts block `APPROVAL_READY`.
- One-order winners stay on the watchlist; a controlled test needs 3 orders.
- Mixed SP/SB data requires ad-type separation.
- No changes are executed.
- Rocketcart live context can make a static harvest row stale or blocked when duplicate exacts, negative conflicts, budget starvation, product-readiness issues, or current-value mismatches appear.
- Even `APPROVAL_READY` rows need a separate approval message naming exact row IDs before execution.
