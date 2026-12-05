# Expected Output

This is the expected output for the synthetic example in this folder. It is written by hand to show the target shape, not a live run.

## 1. Data Coverage And Thresholds

- Scope: `example_us`, US, Sponsored Products, USD. Mode: standalone, read-only. No Amazon Ads change was made.
- Window: 2026-10-28 to 2026-11-26 (30 complete days), pulled 2026-12-01. The window ends before Black Friday, so peak-week conversion and prices do not distort revenue per click.
- Sources: targeting report (10 keywords, 7 campaigns), account context (target ACoS, margins, roles, bidding strategies, days out of budget, inventory, launch stop-loss, 24 oz price history).
- Totals: spend $2,261.20, sales $8,946.00, ACoS 25.3%, 2,318 clicks, 301 orders.
- Target ACoS: 25%. Break-even ACoS: 40% (32 oz), 38% (20 oz), 42% (tumbler), 25% (24 oz at the new $24 price; 40% before 2026-11-20).
- Thresholds: any bid change needs 30 clicks and 3 orders; an increase needs 10 orders; zero-order routing at 30 clicks.
- Bands: decrease when average CPC is above 110% of affordable CPC; increase candidate below 85%; hold between.
- Step caps: 30% down (15% with fewer than 10 orders), 20% up.
- Variant: paid CPC is aimed at affordable CPC; bids are not set equal to it.
- Missing: placement report, search term report, total sales, organic rank, change history.
- Confidence: medium. Sample sizes are adequate for the three proposed changes; the top-of-search effect on K-07 is not sized without the placement report.

## 2. Bid Check Table

| Target | Match | Role | Clicks | Orders | RPC | Avg CPC | Affordable CPC | Break-even CPC | CPC vs affordable | Decision |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| K-01 insulated water bottle | exact | scale | 400 | 40 | $3.00 | $1.60 | $0.75 | $1.20 | 2.13 | Decrease |
| K-02 water bottle 32 oz | exact | scale | 300 | 45 | $4.50 | $1.00 | $1.13 | $1.80 | 0.89 | Hold (band) |
| K-03 insulated bottle with straw | phrase | discovery | 250 | 30 | $3.60 | $0.70 | $0.90 | $1.44 | 0.78 | Increase |
| K-04 stainless steel water bottle | broad | discovery | 18 | 1 | $1.67 | $0.90 | $0.42 | $0.67 | 2.16 | Hold (low sample) |
| K-05 kids water bottle | broad | discovery | 120 | 0 | $0.00 | $0.80 | n/a | n/a | n/a | Route to wasted-spend triage |
| K-06 fernhollow | exact | brand defense | 500 | 100 | $6.00 | $0.50 | $1.50 | $2.40 | 0.33 | Hold (protected) |
| K-07 20 oz water bottle | exact | scale | 200 | 20 | $2.40 | $1.30 | $0.60 | $0.91 | 2.17 | Decrease + investigate |
| K-08 insulated tumbler 30 oz | exact | launch | 150 | 12 | $2.80 | $1.40 | $1.68 at 60% stop-loss | $1.18 | 0.83 vs stop-loss | Hold (launch inside stop-loss) |
| K-09 leakproof water bottle | exact | scale | 160 | 20 | $3.60 blended | $1.00 | $0.90 blended | $1.44 old price | 1.11 blended | Needs data (price change) |
| K-10 water bottle with handle | exact | scale | 220 | 33 | $4.50 | $0.70 | $1.13 | $1.80 | 0.62 | Increase blocked (budget-capped) |

## 3. Proposed Bid Changes

| Row | Target | Current bid | Uncapped bid | Proposed bid | Change | Step-capped | Expected CPC after | Affordable CPC |
|---|---|---:|---:|---:|---:|---|---:|---:|
| R-01 | K-01 insulated water bottle | $1.80 | $0.84 | $1.26 | -30% | yes | $1.12 | $0.75 |
| R-02 | K-07 20 oz water bottle | $1.00 | $0.46 | $0.70 | -30% | yes | $0.91 | $0.60 |
| R-03 | K-03 insulated bottle with straw | $0.90 | $1.16 | $1.08 | +20% | yes | $0.84 | $0.90 |

R-01 and R-02 stay above affordable CPC after one step. Plan a second step after the 7-day check if CPC moved as expected. R-02's expected CPC ($0.91) is at break-even ($0.91), so the first step stops the loss but does not reach the target.

### Action Rows

```text
row_id: R-01
action_type: bid_decrease
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-3001 | ad_group_id: AG-3101 | target_id: K-01 | target_text: insulated water bottle | match_type: exact | advertised_asin: B0SYNTH201
current_bid: 1.80 | uncapped_bid: 0.84 | proposed_bid: 1.26 | delta_pct: -30% | step_capped: yes
clicks: 400 | spend: 640.00 | orders: 40 | sales: 1200.00 | acos: 53.3% | rpc: 3.00 | avg_cpc: 1.60 | affordable_cpc: 0.75 | break_even_cpc: 1.20 | cpc_to_affordable: 2.13
bidding_strategy: dynamic_down_only | placement_note: none | budget_capped: no (2 of 30 days) | inventory_gate_result: n/a (decrease) | price_change_in_window: no
expected_cpc_after: 1.12
reason: Paid CPC $1.60 is above break-even CPC $1.20; every click loses money on average.
risk: Impressions and orders fall; organic rank on this term may soften. Second step needed to reach affordable CPC.
confidence: high (400 clicks, 40 orders)
approval_text: Approve R-01: lower K-01 "insulated water bottle" exact in C-3001/AG-3101 from $1.80 to $1.26.
preflight_checks: K-01 enabled; current bid still $1.80; no bid edit in the last 7 days.
readback_checks: K-01 bid reads $1.26.
monitoring_3d: Readback confirmed; impressions not down more than 60%.
monitoring_7d: Avg CPC near $1.12; if so, plan step 2 toward $0.84.
monitoring_14d: Orders and RPC versus window.
rollback: Restore $1.80 if orders drop more than 40% with ACoS not improved, or impressions drop more than 60% in 3 days.
```

```text
row_id: R-02
action_type: bid_decrease
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-3004 | ad_group_id: AG-3401 | target_id: K-07 | target_text: 20 oz water bottle | match_type: exact | advertised_asin: B0SYNTH202
current_bid: 1.00 | uncapped_bid: 0.46 | proposed_bid: 0.70 | delta_pct: -30% | step_capped: yes
clicks: 200 | spend: 260.00 | orders: 20 | sales: 480.00 | acos: 54.2% | rpc: 2.40 | avg_cpc: 1.30 | affordable_cpc: 0.60 | break_even_cpc: 0.91 | cpc_to_affordable: 2.17
bidding_strategy: dynamic_up_and_down | placement_note: +50% top of search; paid CPC above bid | budget_capped: no (1 of 30 days) | inventory_gate_result: n/a (decrease) | price_change_in_window: no
expected_cpc_after: 0.91
reason: Paid CPC $1.30 is above break-even CPC $0.91. Revenue per click is $2.40, so the affordable CPC at 25% is $0.60.
risk: The strategy and top-of-search adjustment keep raising paid CPC above the base bid; see I-01. Ranking on this term may soften.
confidence: medium (200 clicks, 20 orders; placement report missing)
approval_text: Approve R-02: lower K-07 "20 oz water bottle" exact in C-3004/AG-3401 from $1.00 to $0.70.
preflight_checks: K-07 enabled; current bid still $1.00; campaign strategy and placement adjustment unchanged.
readback_checks: K-07 bid reads $0.70.
monitoring_3d: Readback confirmed; impressions not down more than 60%.
monitoring_7d: Avg CPC near $0.91; review I-01 before step 2.
monitoring_14d: Orders and RPC versus window.
rollback: Restore $1.00 if orders drop more than 40% with ACoS not improved.
```

```text
row_id: R-03
action_type: bid_increase
write_readiness: APPROVAL_REQUIRED
role: discovery | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-3002 | ad_group_id: AG-3201 | target_id: K-03 | target_text: insulated bottle with straw | match_type: phrase | advertised_asin: B0SYNTH201
current_bid: 0.90 | uncapped_bid: 1.16 | proposed_bid: 1.08 | delta_pct: +20% | step_capped: yes
clicks: 250 | spend: 175.00 | orders: 30 | sales: 900.00 | acos: 19.4% | rpc: 3.60 | avg_cpc: 0.70 | affordable_cpc: 0.90 | break_even_cpc: 1.44 | cpc_to_affordable: 0.78
bidding_strategy: dynamic_down_only | placement_note: none | budget_capped: no (0 of 30 days) | inventory_gate_result: pass (80 days >= 54) | price_change_in_window: no
expected_cpc_after: 0.84
reason: Paid CPC $0.70 is 78% of affordable CPC with 30 orders; the campaign has budget room and the ASIN has stock.
risk: Higher CPC may not bring proportionally more clicks; RPC may drop as new traffic is less qualified.
confidence: medium-high (250 clicks, 30 orders)
approval_text: Approve R-03: raise K-03 "insulated bottle with straw" phrase in C-3002/AG-3201 from $0.90 to $1.08.
preflight_checks: K-03 enabled; current bid still $0.90; C-3002 not out of budget in the last 7 days; B0SYNTH201 days of supply still >= 54.
readback_checks: K-03 bid reads $1.08.
monitoring_3d: Readback confirmed; spend not above campaign budget.
monitoring_7d: Avg CPC near $0.84; ACoS at or below 25%.
monitoring_14d: Clicks and orders up; RPC not below $3.24 (10% drop).
rollback: Restore $0.90 if ACoS goes above 25% for 7 days or RPC drops more than 10%.
```

## 4. Held And Routed Targets

| Row | Target | Status | Why | What would change it |
|---|---|---|---|---|
| H-01 | K-02 water bottle 32 oz | `PLANNING_ONLY` hold | CPC is 89% of affordable, inside the hold band. | Recheck next cycle. |
| H-02 | K-04 stainless steel water bottle | `PLANNING_ONLY` hold | 18 clicks and 1 order is below the 30-click, 3-order threshold. | 30 clicks and 3 orders. |
| H-03 | K-05 kids water bottle | `PLANNING_ONLY` investigate | 120 clicks, $96.00 spend, 0 orders. The formula would say bid $0, which is a pause that skips the triage checks. | Run `amazon-wasted-spend-triage` with the search term report. |
| H-04 | K-06 fernhollow | `PLANNING_ONLY` hold | Brand defense is protected. CPC at 33% of affordable is normal for branded terms and is not a reason to bid up. | User asks for a change with a reason, for example competitor ads on brand terms. |
| H-05 | K-08 insulated tumbler 30 oz | `PLANNING_ONLY` hold | Launch. ACoS 50% is inside the 60% stop-loss; CPC $1.40 is 83% of the $1.68 stop-loss CPC. Against the mature 25% target it would look like a cut, which is the wrong test. | Over the stop-loss for 7 or more days. |
| H-06 | K-09 leakproof water bottle | `NEEDS_DATA` | Price went from $30 to $24 on 2026-11-20. Blended RPC ($3.60) mixes two prices. After the change: 7 days, 28 clicks, 4 orders, RPC $3.43. That is below 14 days and 30 clicks. At $24 break-even ACoS is 25%, equal to target, so the post-change ACoS of 29.2% may already be losing money. | Re-pull 2026-11-20 to 2026-12-03 (14 days) once it settles, on or after 2026-12-06 (windows end at T-3), and rerun this target first. |
| H-07 | K-10 water bottle with handle | `BLOCKED` bid_increase | CPC at 62% of affordable with 33 orders, but C-3006 was out of budget 25 of 30 days. A higher bid would raise CPC without buying more clicks. | Run `amazon-budget-reallocation-planner` for C-3006 first. |

## 5. Investigate

```text
row_id: I-01
action_type: investigate
write_readiness: PLANNING_ONLY
campaign_id: C-3004
finding: Paid CPC $1.30 is 30% above the $1.00 base bid. The campaign uses dynamic up-and-down bidding with a +50% top-of-search adjustment.
next_step: Pull the placement report for C-3004. If top of search carries most of the spend at a lower RPC, review the strategy and adjustment by hand (a placement review skill is on the roadmap). This skill does not change them.
```

## 6. Monitoring Plan

| Check | R-01, R-02 (decreases) | R-03 (increase) |
|---|---|---|
| 3 days | Readback; impressions not down more than 60% | Readback; campaign not out of budget |
| 7 days | Avg CPC near expected; decide step 2 | Avg CPC near $0.84; ACoS at or below 25% |
| 14 days | Orders and RPC versus window; rollback if orders down more than 40% with ACoS not improved | Clicks and orders up; rollback if ACoS above 25% for 7 days or RPC down more than 10% |

## 7. Missing Data / Next Pulls

1. K-09: 14 days after the price change (2026-11-20 to 2026-12-03). Highest priority, because break-even now equals target.
2. Placement report for C-3004 (I-01).
3. Search term report for K-05, for wasted-spend triage.
4. Change history, to confirm no recent bid edits before R-01 to R-03.
5. Total sales and organic rank, to judge the decreases' effect beyond ads.

No change was made. Approve rows by ID, for example "Approve R-01 and R-03".
