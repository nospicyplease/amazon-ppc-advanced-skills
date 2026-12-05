# Expected Output

## Data Coverage And Thresholds

- Account `example_us`, US, USD, Sponsored Products only. Window 2026-10-30 to 2026-11-28 (30 complete days); the last 3 days before the 2026-12-02 pull are excluded for attribution lag. The window includes Thanksgiving to Black Friday (2026-11-26 to 2026-11-28); the reports have no daily split, so that peak cannot be read separately, and confidence is one step lower than it would be outside the peak.
- Used: search term report, targeting report (reconciles with the search term report), campaign structure, current negatives, account context with margins, target ACoS, branded terms, own ASINs, and launch details.
- Missing: purchased-product report, placement report, total sales (no TACoS), organic rank, change history.
- Mode: standalone. No live Amazon Ads connection was used, so no row is `APPROVAL_READY`; every write row needs live preflight first.

Thresholds (no user overrides given, so defaults apply):

| | B0SYNTH001 (Classic) | B0SYNTH002 (Cork, launch) |
|---|---|---|
| Break-even ACoS | 35% (margin before ads) | 40% |
| Target CPA | $40.00 x 25% = $10.00 | $55.00 x 25% = $13.75 |
| Baseline CVR | 41 orders / 753 clicks = 5.44% | 10 / 185 = 5.41% |
| Click gate | max(20, ceil(3 / 0.0544)) = 56 | 56 |
| Click gate, clearly irrelevant terms | max(20, ceil(2 / 0.0544)) = 37 | 37 |
| Spend gate (zero orders) | $15.00 | $20.63 |
| Pause gate | $20.00 | $27.50 |

Confidence: medium-high for zero-order waste rows; medium for bid-downs (no placement report); low for judging the launch (its objective is organic rank, which is missing).

## Spend Summary

| Bucket | Spend | Share |
|---|---:|---:|
| Launch support | $303.50 | 25.8% |
| True waste (entities) | $308.80 | 26.3% |
| Not waste | $210.00 | 17.9% |
| Low-sample noise | $152.10 | 12.9% |
| Strategic | $125.80 | 10.7% |
| Brand defense | $74.40 | 6.3% |
| **Total** | **$1,174.60** | 100% |

- **True waste: $168.80** (14.4% of spend). Zero-order entities count in full ($96.40); above-break-even entities count only the spend above 35% break-even (`thick yoga mat` $24.00, `extra long yoga mat` $48.40).
- **Strategic overspend: $60.00**, from `rivalco yoga mat` above its 60% conquest tolerance. Reported separately, not as waste.
- **Flagged protected cut: $58.50**, `cork yoga block` in the launch campaign. Not counted as waste because it is launch-tagged.

## Spend Classification Table

| Search term | Campaign / Ad group | Clicks | Spend | Orders | ACoS | Bucket | Protected | Why |
|---|---|---:|---:|---:|---:|---|---|---|
| `terrafold yoga mat` | SP-BRAND-DEFENSE / brand-kw | 40 | 28.00 | 6 | 11.7% | brand defense | yes (branded) | Efficient brand term. |
| `terrafold mat strap` | SP-CLASSIC-BROAD / broad-generic | 22 | 26.40 | 0 | - | brand defense | yes (branded) | Branded, below click gate; brand sells no strap. |
| `b0synth002` | SP-BRAND-DEFENSE / own-asin-pt | 25 | 20.00 | 0 | - | brand defense | yes (own ASIN) | Own-ASIN defense target. |
| `cork yoga mat` | SP-CORK-LAUNCH / launch-kw | 140 | 245.00 | 10 | 44.5% | launch support | yes (launch) | Above 40% break-even, below 60% stop-loss. |
| `cork yoga block` | SP-CORK-LAUNCH / launch-kw | 45 | 58.50 | 0 | - | launch support | yes (launch) | Irrelevant (block, not mat); passes gates. |
| `rivalco yoga mat` | SP-CONQUEST / competitor-brand-kw | 60 | 84.00 | 1 | 210.0% | strategic | yes (conquest) | Declared conquest; above 60% tolerance. |
| `b0compet01` | SP-CONQUEST / competitor-asin-pt | 38 | 41.80 | 2 | 52.3% | strategic | yes (conquest) | Declared conquest; within 60% tolerance. |
| `eco yoga mat` | SP-CLASSIC-BROAD / broad-generic | 9 | 10.80 | 0 | - | low-sample noise | no | 9 of 56 clicks. |
| `travel yoga mat foldable` | SP-CLASSIC-BROAD / broad-generic | 30 | 39.00 | 0 | - | low-sample noise | no | Passes $15 spend gate but 30 of 56 clicks. |
| `yoga mat towel` | SP-CLASSIC-AUTO / auto-classic | 40 | 48.00 | 0 | - | true waste | no | Irrelevant accessory; 0 orders past both gates (37-click irrelevant gate). |
| `yoga mat bag` | SP-CLASSIC-AUTO / auto-classic | 38 | 41.80 | 0 | - | true waste | no | Irrelevant accessory; 0 orders past both gates (37-click irrelevant gate). |
| `yoga mat bag large` | SP-CLASSIC-AUTO / auto-classic | 6 | 6.60 | 0 | - | true waste | no | Same irrelevant family; family total 44 clicks, $48.40. |
| `cheap yoga mat` | SP-CLASSIC-AUTO / auto-classic | 45 | 49.50 | 0 | - | low-sample noise | no | Relevant price-led term: 45 of 56 clicks. |
| `thick yoga mat` | SP-CLASSIC-EXACT / exact-generic | 120 | 150.00 | 9 | 41.7% | true waste | no | 9 orders, above 35% break-even. |
| `extra long yoga mat` | SP-CLASSIC-BROAD / broad-generic | 52 | 62.40 | 1 | 156.0% | true waste | no | Wrong size for a standard 72 in mat, so the 37-click irrelevant gate applies; far above break-even. |
| `b0compet07` | SP-CLASSIC-PT / category-pt | 48 | 52.80 | 0 | - | low-sample noise | no | Competitor ASIN target, so the full gate applies: 48 of 56 clicks. |
| `cheap yoga mat thick` | SP-CLASSIC-AUTO / auto-classic | 30 | 33.00 | 3 | 27.5% | not waste | no | Below break-even. |
| `yoga mat for men` | SP-CLASSIC-AUTO / auto-classic | 30 | 33.00 | 3 | 27.5% | not waste | no | Below break-even. |
| `non slip yoga mat` | SP-CLASSIC-BROAD / broad-generic | 70 | 84.00 | 8 | 26.3% | not waste | no | Below break-even. |
| `yoga mat for women` | SP-CLASSIC-BROAD / broad-generic | 50 | 60.00 | 8 | 18.8% | not waste | no | Within target. |

## Action Rows

All rows: account `example_us`, marketplace US, ad type SP, mode standalone, execution status `not_executed`.

| row_id | action_type | write_readiness | bucket | protected | campaign_id / ad_group_id | entity | current_value | proposed_value | waste_spend | blast_radius / recent_orders_check | reason | confidence |
|---|---|---|---|---|---|---|---|---|---:|---|---|---|
| W-01 | negative_exact | APPROVAL_REQUIRED | true waste | no | C-1001 / AG-1101 | `yoga mat towel`, ad-group scope | not negated | negative exact | 48.00 | exact only; 0 orders account-wide | Irrelevant accessory, 40 clicks, 0 orders | medium-high |
| W-02 | negative_phrase | APPROVAL_REQUIRED | true waste | no | C-1001 / AG-1101 | `yoga mat bag`, ad-group scope | not negated | negative phrase | 48.40 | covers `yoga mat bag` (38 clicks, 0 orders) and `yoga mat bag large` (6, 0); no other term in the report matches; 0 orders | Irrelevant accessory family | medium-high |
| W-03 | monitor | PLANNING_ONLY | low-sample noise | no | C-1001 / AG-1101 | `cheap yoga mat` | - | re-check at 56 clicks; then negative exact (not phrase) if still 0 orders | 0 | - | 45 of 56 clicks, 0 orders | - |
| W-04 | bid_down | APPROVAL_REQUIRED | true waste | no | C-1003 / AG-1301 | keyword `KW-1301-01` `thick yoga mat` exact | bid 1.60 | bid 1.36 (ratio 0.25 / 0.417 = 0.60, capped at 0.85 because it has under 10 orders) | 24.00 | 9 orders, so no negative or pause | ACoS 41.7% above 35% break-even | medium |
| W-05 | bid_down | NEEDS_DATA | true waste | no | C-1002 / AG-1201 | keyword `KW-1201-02` `extra long yoga mat` phrase | missing | current bid x 0.85 (1 order, past the 37-click irrelevant gate) | 48.40 | 1 order, so bid-down before any negative | ACoS 156%; current bid missing from targeting report | medium |
| W-06 | monitor | PLANNING_ONLY | low-sample noise | no | C-1007 / AG-1701 | product target `PT-1701-01` `asin="B0COMPET07"` | enabled, bid 1.20 | re-check at 56 clicks; then pause if still 0 orders | 0 | - | 48 of 56 clicks; $52.80 already past the $20 pause gate | - |
| W-07 | negative_exact | APPROVAL_REQUIRED | launch support | **yes (launch-tagged)** | C-1005 / AG-1501 | `cork yoga block`, ad-group scope | not negated | negative exact | 0 (protected) | exact only; 0 orders | Irrelevant (block, not mat), 45 clicks, 0 orders. Launch owner must confirm. | medium |
| W-08 | bid_down | APPROVAL_REQUIRED | strategic | **yes (conquest role)** | C-1006 / AG-1602 | keyword `KW-1602-01` `rivalco yoga mat` exact | bid 1.80 | bid 1.53 (ratio 0.60 / 2.10 = 0.29, capped at 0.85: 1 order, past the 56-click gate) | 0 (strategic overspend 60.00) | 1 order; conquest role, so no negative | ACoS 210% vs 60% tolerance. Conquest owner must confirm. | medium |
| W-09 | investigate | PLANNING_ONLY | brand defense | **yes (branded)** | C-1002 / AG-1201 | `terrafold mat strap` | - | confirm whether a strap exists or is planned | 0 | - | Branded, 22 clicks, below gate; a negative here could hide future brand demand | low |
| W-10 | investigate | PLANNING_ONLY | brand defense | **yes (own ASIN)** | C-1004 / AG-1402 | product target `PT-1402-01` `asin="B0SYNTH002"` | enabled, bid 0.80 | confirm the defense goal for Classic ads on the Cork page | 0 | - | 25 clicks, 0 orders; incrementality cannot be concluded | low |
| W-11 | monitor | PLANNING_ONLY | launch support | **yes (launch)** | C-1005 / AG-1501 | keyword `KW-1501-01` `cork yoga mat` exact | bid 1.90 | no change | 0 | - | ACoS 44.5% under 60% stop-loss; $10.12/day vs $40 cap | low |
| W-12 | monitor | PLANNING_ONLY | low-sample noise | no | C-1002 / AG-1201 | `travel yoga mat foldable` | - | re-check at 56 clicks | 0 | - | 30 of 56 clicks | - |
| W-13 | monitor | PLANNING_ONLY | low-sample noise | no | C-1002 / AG-1201 | `eco yoga mat` | - | re-check at 56 clicks | 0 | - | 9 of 56 clicks | - |
| W-14 | monitor | PLANNING_ONLY | strategic | yes (conquest) | C-1006 / AG-1601 | product target `PT-1601-01` `asin="B0COMPET01"` | bid 1.10 | no change | 0 | - | ACoS 52.3% within 60% tolerance | medium |

Per-row fields for the write rows (W-01, W-02, W-04, W-05, W-07, W-08):

- **approval_text**: "Approve row W-0n: <action> on <entity> in <campaign_id>/<ad_group_id>, from <current_value> to <proposed_value>." W-07 adds: "Launch owner confirms `cork yoga block` is irrelevant to the cork mat launch." W-08 adds: "Conquest owner confirms a 15% cut on `rivalco yoga mat`."
- **preflight_checks**: entity ID and state still match; current bid still matches (W-04, W-08); negative not already present and no conflict in the current negatives list (W-01, W-02, W-07); for W-02, re-run blast radius on fresh search term data.
- **readback_checks**: read back the negative, bid, or state after the change; report `readback_pending` until it is confirmed.
- **monitoring_7d / monitoring_14d**: see the Monitoring Plan.

W-05 stays `NEEDS_DATA` until the current bid for `KW-1201-02` is provided. The write rows cannot become `APPROVAL_READY` in standalone mode; they need live preflight.

## Blocked And Protected Cuts

| Considered cut | Decision | Reason |
|---|---|---|
| negative phrase `cheap yoga mat` | BLOCKED | Blast radius covers `cheap yoga mat thick` (30 clicks, 3 orders, ACoS 27.5%). The exact term is also below the 56-click gate (W-03). |
| negative or pause on `terrafold mat strap`, `terrafold yoga mat`, or `PT-1402-01` | BLOCKED | Brand defense and own-ASIN defense. Only `investigate` (W-09, W-10). |
| bid-down or pause on `KW-1501-01` `cork yoga mat` | BLOCKED | Launch support: ACoS 44.5% is above mature break-even but below the 60% stop-loss. |
| negative on `rivalco yoga mat` | BLOCKED | Declared conquest. Bid-down first (W-08); review a negative only if ACoS stays above tolerance after 14 days. |
| negative on `extra long yoga mat` | Deferred | 1 order in the window. Bid-down first (W-05). |
| bid-down on auto targets `T-1101-01` (ACoS 108.7%) and `T-1101-02` (ACoS 67.8%) | Deferred | Most of their excess comes from `yoga mat towel` and `yoga mat bag`, which W-01 and W-02 negate, and `cheap yoga mat`, still below the gate (W-03). Re-check the targets 14 days after the negatives are live. |
| negatives on `eco yoga mat`, `travel yoga mat foldable`, `cheap yoga mat`; pause on `PT-1701-01` | BLOCKED | Below the 56-click gate for relevant and competitor terms. |

## Watchlist

- `travel yoga mat foldable`: 30 clicks, $39.00, 0 orders. Re-check at 56 clicks; if still 0 orders, it becomes a negative exact candidate.
- `eco yoga mat`: 9 clicks. Re-check at 56 clicks.
- `cheap yoga mat`: 45 clicks, $49.50, 0 orders. Re-check at 56 clicks; then negative exact, never phrase.
- `PT-1701-01` (`B0COMPET07`): 48 clicks, $52.80, 0 orders. Re-check at 56 clicks; then pause.
- `b0compet01`: within tolerance; re-check monthly.

## Monitoring Plan

| Row | 7-day check | 14-day check | Rollback |
|---|---|---|---|
| W-01, W-02, W-07 | Negated terms show $0 spend; `cheap yoga mat thick` and other converting terms keep impressions. | AG-1101 orders not down more than its spend; AG-1501 cork mat orders unchanged. | Remove the negative if a covered converting term lost orders. |
| W-04, W-08 | Clicks down less than 50%; ACoS moving toward 25% (W-04) or 60% (W-08). | W-04 ACoS at or below 35% with orders down no more than 30%. W-08 at or below 60%, or review a negative. | Restore half the cut if orders fell more than 30%. |
| W-11 | Launch ACoS under 60%, daily spend under $40. | Organic rank for `cork yoga mat` moving toward page 1 (needs rank data). | Cut bid 30% if ACoS crosses 60% for 7 days. |

## Missing Data / Next Pulls

1. Organic rank for `cork yoga mat`: without it the launch cannot be judged against its objective.
2. Current bid for `KW-1201-02`: unblocks W-05.
3. Placement report: shows whether placement modifiers, not bids, drive CPC on W-04 and W-08.
4. Total sales / business report: needed for TACoS before calling the account over-spent overall.
5. Purchased-product report: shows whether any "waste" terms sold a different ASIN.
6. Change history: rules out recent bid or listing changes behind the high-ACoS rows.

No changes were executed. Any write needs approval of exact row IDs, live preflight, readback, and the monitoring above.
