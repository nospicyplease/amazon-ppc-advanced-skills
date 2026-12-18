# Expected Output

## Result

- True waste is **$168.80** (14.4% of $1,174.60 spend, 30 days to 2026-11-28).
- 6 rows need your approval: 3 negatives and 3 bid-downs. W-07 needs the launch owner, W-08 the conquest owner, W-05 the current bid.
- Brand, own-ASIN, launch, and conquest spend is not counted as waste. 4 terms are held until they reach 56 clicks.
- Caveat: the window includes Black Friday and no live check was run, so nothing is ready to apply until live preflight.

## Changes To Approve

| Row | Entity | Change (current > proposed) | Why | Status |
|---|---|---|---|---|
| W-01 | `yoga mat towel`, AG-1101 | not negated > negative exact | Irrelevant accessory, 40 clicks, 0 orders | APPROVAL_REQUIRED |
| W-02 | `yoga mat bag`, AG-1101 | not negated > negative phrase | Irrelevant family, 44 clicks, 0 orders; blocks nothing else | APPROVAL_REQUIRED |
| W-04 | `thick yoga mat` exact, KW-1301-01 | bid $1.60 > $1.36 | ACoS 41.7% vs 35% break-even, 9 orders (15% cap) | APPROVAL_REQUIRED |
| W-05 | `extra long yoga mat` phrase, KW-1201-02 | bid missing > current x 0.85 | ACoS 156%, 1 order | NEEDS_DATA (current bid) |
| W-07 | `cork yoga block`, AG-1501 (launch) | not negated > negative exact | Irrelevant to the cork mat launch, 45 clicks, 0 orders | APPROVAL_REQUIRED, launch owner confirms |
| W-08 | `rivalco yoga mat` exact, KW-1602-01 (conquest) | bid $1.80 > $1.53 | ACoS 210% vs 60% tolerance | APPROVAL_REQUIRED, conquest owner confirms |

APPROVAL_REQUIRED means specific enough to approve, but a live check of current values must run before anything is applied.

## Data Coverage And Thresholds

- `example_us`, Sponsored Products, 7-day sales, 2026-10-30 to 2026-11-28 (last 3 days excluded for attribution lag). Includes Thanksgiving to Black Friday with no daily split, so confidence is one step lower.
- Missing: purchased-product report, placement report, total sales, organic rank, change history.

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

4 more terms are below break-even and get no row: `cheap yoga mat thick`, `yoga mat for men`, `non slip yoga mat`, `yoga mat for women` ($210.00).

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

- **7 days:** negated terms show $0 spend and converting terms keep impressions; W-04 and W-08 clicks down less than 50%.
- **14 days:** AG-1101 and AG-1501 orders not down; W-04 ACoS at or below 35% with orders down no more than 30%; W-08 at or below 60%, else review a negative.
- **Rollback:** remove a negative if a covered converting term lost orders; restore half a bid cut if orders fell more than 30%. Launch (W-11): cut bid 30% if ACoS stays above 60% for 7 days.

## Missing Data / Next Pulls

1. Organic rank for `cork yoga mat`: without it the launch cannot be judged against its objective.
2. Current bid for `KW-1201-02`: unblocks W-05.
3. Placement report: shows whether placement modifiers, not bids, drive CPC on W-04 and W-08.
4. Total sales / business report: needed for TACoS before calling the account over-spent overall.
5. Purchased-product report: shows whether any "waste" terms sold a different ASIN.
6. Change history: rules out recent bid or listing changes behind the high-ACoS rows.

## Action Rows (CSV)

Nothing was executed. Approve by row ID; each write row then needs live preflight (IDs, state, and current value still match), readback, and the monitoring above. W-07 and W-08 approval text adds the owner confirmation.

```csv
row_id,action_type,write_readiness,bucket,protected,account,marketplace,ad_type,campaign_id,ad_group_id,entity,current_value,proposed_value,waste_spend,blast_radius_or_recent_orders,reason,confidence
W-01,negative_exact,APPROVAL_REQUIRED,true waste,no,example_us,US,SP,C-1001,AG-1101,yoga mat towel (ad-group scope),not negated,negative exact,48.00,exact only; 0 orders account-wide,"Irrelevant accessory, 40 clicks, 0 orders",medium-high
W-02,negative_phrase,APPROVAL_REQUIRED,true waste,no,example_us,US,SP,C-1001,AG-1101,yoga mat bag (ad-group scope),not negated,negative phrase,48.40,"covers yoga mat bag (38 clicks, 0 orders) and yoga mat bag large (6, 0); nothing else",Irrelevant accessory family,medium-high
W-03,monitor,PLANNING_ONLY,low-sample noise,no,example_us,US,SP,C-1001,AG-1101,cheap yoga mat,-,re-check at 56 clicks; then negative exact if still 0 orders,0,-,"45 of 56 clicks, 0 orders",-
W-04,bid_down,APPROVAL_REQUIRED,true waste,no,example_us,US,SP,C-1003,AG-1301,KW-1301-01 thick yoga mat exact,1.60,1.36,24.00,"9 orders, so no negative or pause","ACoS 41.7% vs 35% break-even; ratio 0.60 capped at 0.85 (under 10 orders)",medium
W-05,bid_down,NEEDS_DATA,true waste,no,example_us,US,SP,C-1002,AG-1201,KW-1201-02 extra long yoga mat phrase,missing,current bid x 0.85,48.40,"1 order, so bid-down before any negative",ACoS 156%; current bid missing,medium
W-06,monitor,PLANNING_ONLY,low-sample noise,no,example_us,US,SP,C-1007,AG-1701,PT-1701-01 asin=B0COMPET07,"enabled, bid 1.20",re-check at 56 clicks; then pause if still 0 orders,0,-,48 of 56 clicks; $52.80 past the $20 pause gate,-
W-07,negative_exact,APPROVAL_REQUIRED,launch support,yes (launch-tagged),example_us,US,SP,C-1005,AG-1501,cork yoga block (ad-group scope),not negated,negative exact,0,exact only; 0 orders,"Irrelevant (block, not mat), 45 clicks, 0 orders; launch owner confirms",medium
W-08,bid_down,APPROVAL_REQUIRED,strategic,yes (conquest),example_us,US,SP,C-1006,AG-1602,KW-1602-01 rivalco yoga mat exact,1.80,1.53,0 (strategic overspend 60.00),"1 order; conquest role, so no negative",ACoS 210% vs 60% tolerance; conquest owner confirms,medium
W-09,investigate,PLANNING_ONLY,brand defense,yes (branded),example_us,US,SP,C-1002,AG-1201,terrafold mat strap,-,confirm whether a strap exists or is planned,0,-,Branded; a negative could hide future brand demand,low
W-10,investigate,PLANNING_ONLY,brand defense,yes (own ASIN),example_us,US,SP,C-1004,AG-1402,PT-1402-01 asin=B0SYNTH002,"enabled, bid 0.80",confirm the defense goal,0,-,"25 clicks, 0 orders; incrementality unknown",low
W-11,monitor,PLANNING_ONLY,launch support,yes (launch),example_us,US,SP,C-1005,AG-1501,KW-1501-01 cork yoga mat exact,1.90,no change,0,-,ACoS 44.5% under 60% stop-loss; $10.12/day vs $40 cap,low
W-12,monitor,PLANNING_ONLY,low-sample noise,no,example_us,US,SP,C-1002,AG-1201,travel yoga mat foldable,-,re-check at 56 clicks,0,-,30 of 56 clicks,-
W-13,monitor,PLANNING_ONLY,low-sample noise,no,example_us,US,SP,C-1002,AG-1201,eco yoga mat,-,re-check at 56 clicks,0,-,9 of 56 clicks,-
W-14,monitor,PLANNING_ONLY,strategic,yes (conquest),example_us,US,SP,C-1006,AG-1601,PT-1601-01 asin=B0COMPET01,bid 1.10,no change,0,-,ACoS 52.3% within 60% tolerance,medium
```
