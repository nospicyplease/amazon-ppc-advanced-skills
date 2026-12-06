# Expected Output

This is the expected output for the synthetic example in this folder. It is written by hand to show the target shape, not a live run.

## 1. Data Coverage And Thresholds

- Scope: `example_us`, US, Sponsored Products, USD. Mode: standalone, read-only. No Amazon Ads change was made.
- Window: 2026-10-27 to 2026-11-25 (30 complete days), pulled 2026-12-06. Ends before Thanksgiving and Black Friday to Cyber Monday, so peak-week conversion does not distort placement RPC. Every day is after 2026-08-10, so off-Amazon placements apply.
- Sources: placement report (5 campaigns, 19 rows), account context (target ACoS, margins, inventory, roles, bidding strategies, modifiers, off-Amazon settings, days out of budget, the rank-push reason and stop-loss).
- Labels: "Top of search (first page)", "Rest of search", "Product pages", "Off Amazon". All mapped; none unmapped.
- Totals: spend $2,658.00, sales $8,180.00, ACoS 32.5%, 2,173 clicks, 174 orders. Off Amazon: $115.00 (4.3% of spend), 153 clicks, 3 orders.
- Target ACoS: 30%. C-4002 (rank push for "burr coffee grinder") is judged against its 60% stop-loss. Break-even ACoS: kettle 45%, grinder 40%, filters 50%.
- Thresholds per campaign and placement: any change needs 30 clicks and 3 orders; an increase needs 10 orders. No pooling.
- Bands: decrease above 110% of affordable CPC; increase candidate below 85%; hold between.
- Step caps on the effective bid `(1 + modifier)`: 30% down (15% under 10 orders), 20% up, 20% either way for protected campaigns with owner confirmation.
- Missing: keyword-level bids, organic rank, change history, total sales.
- P-01 and P-05 touch the same campaign. They are measured on different placement rows (Top of Search and Off Amazon), so neither waits for the other.
- Confidence: medium-high on the three modifier rows and the C-4001 off-Amazon row (all above 10 orders or past both zero-order gates); low on everything held.

## 2. Placement Table

| Campaign | Placement | Modifier | Clicks | Orders | CVR | Avg CPC | RPC | Affordable CPC | CPC vs affordable | Decision |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| C-4001 kettle exact | Top of Search | 30% | 300 | 45 | 15.0% | $1.30 | $6.00 | $1.80 | 0.72 | Increase (P-01) |
| C-4001 | Rest of Search | 0% | 200 | 12 | 6.0% | $0.90 | $2.40 | $0.72 | 1.25 | Over band at 0%: route to bid check (P-06) |
| C-4001 | Product Pages | 0% | 60 | 2 | 3.3% | $0.70 | $1.33 | $0.40 | 1.75 | Insufficient data (2 orders) |
| C-4001 | Off Amazon | n/a | 90 | 0 | 0.0% | $0.80 | $0.00 | n/a | n/a | Limit off-Amazon spend (P-05) |
| C-4002 grinder rank | Top of Search | 150% | 400 | 20 | 5.0% | $2.50 | $3.00 | $1.80 (stop-loss) | 1.39 | Decrease, protected (P-02) + investigate strategy (P-03) |
| C-4002 | Rest of Search | 0% | 150 | 15 | 10.0% | $1.00 | $6.00 | $3.60 (stop-loss) | 0.28 | Increase blocked (inventory) |
| C-4002 | Product Pages | 0% | 50 | 3 | 6.0% | $0.80 | $3.60 | $2.16 (stop-loss) | 0.37 | Insufficient data for an increase (3 orders) |
| C-4002 | Off Amazon | n/a | 40 | 3 | 7.5% | $0.75 | $4.50 | $2.70 (stop-loss) | 0.28 | Keep Increase reach |
| C-4003 grinder product targets | Top of Search | 0% | 45 | 5 | 11.1% | $0.80 | $6.67 | $2.00 | 0.40 | Insufficient data for an increase (5 orders) |
| C-4003 | Rest of Search | 0% | 80 | 6 | 7.5% | $0.80 | $4.50 | $1.35 | 0.59 | Insufficient data for an increase (6 orders) |
| C-4003 | Product Pages | 60% | 350 | 14 | 4.0% | $1.20 | $2.40 | $0.72 | 1.67 | Decrease (P-04) + route base bid (P-07) |
| C-4003 | Off Amazon | n/a | no row | | | | | | | NEEDS_DATA |
| C-4004 filters auto | all placements | 0% | 75 on-Amazon | 4 | | | | | | Insufficient data (campaign) |
| C-4004 | Off Amazon | n/a | 8 | 0 | | $0.50 | | | | Hold, low sample |
| C-4005 kettle brand | Top of Search | 50% | 250 | 40 | 16.0% | $0.60 | $6.40 | $1.92 | 0.31 | Hold (brand defense) |
| C-4005 | Rest of Search, Product Pages | 0% | 60 | 5 | | | | | | Hold (brand defense) |
| C-4005 | Off Amazon | n/a | 15 | 0 | | $0.60 | | | | Hold; already limited |

## 3. Proposed Modifier Changes

| Row | Campaign / placement | Current | Uncapped | Proposed | Effective bid change | Step-capped | Max bid multiplier now / after | Expected CPC after | Affordable CPC |
|---|---|---:|---:|---:|---:|---|---|---:|---:|
| P-01 | C-4001 Top of Search | 30% | 80% | 56% | +20% | yes | 1.30x / 1.56x (down only) | $1.56 | $1.80 |
| P-02 | C-4002 Top of Search | 150% | 80% | 100% | -20% | yes (protected) | 5.0x / 4.0x (up and down) | $2.00 | $1.80 |
| P-04 | C-4003 Product Pages | 60% | -4% (below the 0% floor) | 12% | -30% | yes | 1.60x / 1.12x (fixed) | $0.84 | $0.72 |

P-02 and P-04 stay above affordable CPC after one step. P-04's next step (to 0%) waits for the 7-day check; the rest of the gap is a base-bid question for `amazon-revenue-per-click-bid-check` (P-07).

### Action Rows

```text
row_id: P-01
action_type: modifier_increase
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-4001 | campaign_name: SP-KETTLE-EXACT | placement: Top of Search | advertised_asins: B0SYNTH301
current_modifier: 30% | uncapped_modifier: 80% | proposed_modifier: 56% | effective_bid_change_pct: +20% | step_capped: yes
current_off_amazon_setting: n/a | proposed_off_amazon_setting: n/a
bidding_strategy: dynamic_down_only | max_bid_multiplier_now: 1.30 | max_bid_multiplier_after: 1.56
clicks: 300 | spend: 390.00 | orders: 45 | sales: 1800.00 | cvr: 15.0% | acos: 21.7% | rpc: 6.00 | avg_cpc: 1.30 | affordable_cpc: 1.80 | break_even_cpc: 2.70 | cpc_to_affordable: 0.72
budget_capped: no (3 of 30 days) | inventory_gate_result: pass (75 days vs 45)
expected_cpc_after: 1.56
reason: Top of Search converts at 15.0% against 10.5% for the campaign and pays $1.30 against $1.80 affordable.
risk: More Top of Search spend in a campaign whose Rest of Search is over target (P-06). Watch campaign ACoS, not only the placement.
confidence: high (300 clicks, 45 orders)
approval_text: Approve P-01: raise the Top of Search placement adjustment on C-4001 SP-KETTLE-EXACT from 30% to 56%.
preflight_checks: C-4001 enabled; Top of Search adjustment still 30%; strategy still dynamic down only; no modifier edit in the last 7 days; out-of-budget days still under half.
readback_checks: Top of Search adjustment reads 56%.
monitoring_3d: Readback confirmed; campaign not out of budget.
monitoring_7d: Top of Search CPC near $1.56; ACoS on the placement still under 30%.
monitoring_14d: Top of Search orders and RPC versus the window; campaign ACoS.
rollback: Restore 30% if Top of Search ACoS goes above 33% (1.10 x target) or campaign orders fall more than 25% with ACoS not improved.
```

```text
row_id: P-02
action_type: modifier_decrease
write_readiness: APPROVAL_REQUIRED
role: rank_push | protected: yes
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-4002 | campaign_name: SP-GRINDER-RANK | placement: Top of Search | advertised_asins: B0SYNTH302
current_modifier: 150% | uncapped_modifier: 80% | proposed_modifier: 100% | effective_bid_change_pct: -20% | step_capped: yes (protected cap)
current_off_amazon_setting: n/a | proposed_off_amazon_setting: n/a
bidding_strategy: dynamic_up_and_down | max_bid_multiplier_now: 5.0 | max_bid_multiplier_after: 4.0
clicks: 400 | spend: 1000.00 | orders: 20 | sales: 1200.00 | cvr: 5.0% | acos: 83.3% | rpc: 3.00 | avg_cpc: 2.50 | affordable_cpc: 1.80 (60% stop-loss) | break_even_cpc: 1.20 | cpc_to_affordable: 1.39
budget_capped: no (4 of 30 days) | inventory_gate_result: n/a (decrease)
expected_cpc_after: 2.00
reason: Top of Search ACoS 83.3% is past the 60% stop-loss, and it converts at 5.0% against 6.3% for the campaign and 10.0% on Rest of Search. Raising it would buy more of the weakest clicks.
risk: Less Top of Search share on "burr coffee grinder" while the rank push is running; organic rank may move more slowly. Owner confirmation required.
confidence: high (400 clicks, 20 orders)
approval_text: Approve P-02 (owner confirmation for rank-push campaign): lower the Top of Search placement adjustment on C-4002 SP-GRINDER-RANK from 150% to 100%.
preflight_checks: C-4002 enabled; Top of Search adjustment still 150%; strategy still dynamic up and down; owner confirmed the rank-push trade-off.
readback_checks: Top of Search adjustment reads 100%.
monitoring_3d: Readback confirmed; Top of Search impressions not down more than 60%.
monitoring_7d: Top of Search CPC near $2.00; organic rank for "burr coffee grinder" versus the start.
monitoring_14d: Top of Search ACoS against the 60% stop-loss; campaign orders.
rollback: Restore 150% if campaign orders fall more than 25% with ACoS not improved, or the owner reports rank loss that outweighs the saving.
```

```text
row_id: P-04
action_type: modifier_decrease
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-4003 | campaign_name: SP-GRINDER-PAT | placement: Product Pages | advertised_asins: B0SYNTH302
current_modifier: 60% | uncapped_modifier: -4% (below the 0% floor) | proposed_modifier: 12% | effective_bid_change_pct: -30% | step_capped: yes
current_off_amazon_setting: n/a | proposed_off_amazon_setting: n/a
bidding_strategy: fixed | max_bid_multiplier_now: 1.60 | max_bid_multiplier_after: 1.12
clicks: 350 | spend: 420.00 | orders: 14 | sales: 840.00 | cvr: 4.0% | acos: 50.0% | rpc: 2.40 | avg_cpc: 1.20 | affordable_cpc: 0.72 | break_even_cpc: 0.96 | cpc_to_affordable: 1.67
budget_capped: no (0 of 30 days) | inventory_gate_result: n/a (decrease)
expected_cpc_after: 0.84
reason: Product Pages pays $1.20 against $0.96 break-even; every click there loses money on average.
risk: Fewer product-page impressions on competitor detail pages; second step and a base-bid review needed to reach target.
confidence: high (350 clicks, 14 orders)
approval_text: Approve P-04: lower the Product Pages placement adjustment on C-4003 SP-GRINDER-PAT from 60% to 12%.
preflight_checks: C-4003 enabled; Product Pages adjustment still 60%; strategy still fixed.
readback_checks: Product Pages adjustment reads 12%.
monitoring_3d: Readback confirmed; Product Pages impressions not down more than 60%.
monitoring_7d: Product Pages CPC near $0.84; if so, plan step 2 to 0%.
monitoring_14d: Product Pages orders and ACoS versus the window.
rollback: Restore 60% if campaign orders fall more than 25% with ACoS not improved.
```

## 4. Off-Amazon Review

| Campaign | Setting | Off Amazon row | Decision | Status |
|---|---|---|---|---|
| C-4001 | Increase reach | 90 clicks, $72.00, 0 orders | Limit off-Amazon spend (P-05) | APPROVAL_REQUIRED |
| C-4002 | Increase reach | 40 clicks, 3 orders, CPC 0.28 of stop-loss affordable | Keep Increase reach | PLANNING_ONLY |
| C-4003 | Increase reach | missing | Re-pull the placement report with off-Amazon placements | NEEDS_DATA |
| C-4004 | Increase reach | 8 clicks, 0 orders | Hold, low sample | PLANNING_ONLY |
| C-4005 | Limit off-Amazon spend | 15 clicks, 0 orders | Hold; already limited | PLANNING_ONLY |

```text
row_id: P-05
action_type: off_amazon_setting
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-4001 | campaign_name: SP-KETTLE-EXACT | placement: Off Amazon | advertised_asins: B0SYNTH301
current_modifier: n/a | proposed_modifier: n/a (placement adjustments do not apply off Amazon)
current_off_amazon_setting: Increase reach | proposed_off_amazon_setting: Limit off-Amazon spend
bidding_strategy: dynamic_down_only
clicks: 90 | spend: 72.00 | orders: 0 | sales: 0.00 | avg_cpc: 0.80
zero_order_gates: clicks 90 >= 29 (baseline CVR 10.5%); spend $72.00 >= $18.00 (1.5 x $12.00 target CPA)
reason: 90 off-Amazon clicks and no orders, past both zero-order gates. Cutting the Top of Search adjustment would not change this spend.
risk: Some off-Amazon reach is lost; limiting lowers off-Amazon delivery but does not stop it.
confidence: medium-high
approval_text: Approve P-05: change the off-Amazon setting on C-4001 SP-KETTLE-EXACT from Increase reach to Limit off-Amazon spend.
how_to_apply: Campaign settings in the console, or the "Off-Amazon ad serving" column on the C-4001 Campaign row of a fresh US Sponsored Products bulksheet, using the value that column lists for limiting.
preflight_checks: C-4001 still set to Increase reach.
readback_checks: Setting reads Limit off-Amazon spend.
monitoring_3d: Readback confirmed.
monitoring_7d: Off Amazon share of C-4001 spend lower than the window's 10.5% ($72.00 / $684.00).
monitoring_14d: C-4001 total orders and on-Amazon spend.
rollback: Restore Increase reach if C-4001 orders fall more than 25% with ACoS not improved.
```

## 5. Held, Blocked, And Routed

- **Raising C-4002 Top of Search for rank: not recommended.** Top of Search converts at 5.0% against 6.3% for the campaign and 10.0% on Rest of Search, and it is already past the 60% stop-loss at 83.3% ACoS. Under dynamic up and down, a click there can already cost up to 5.0x the base bid. A higher modifier buys more of the clicks that lose money most.
- **P-03 investigate, PLANNING_ONLY:** C-4002 uses dynamic up and down while Top of Search is above its band (1.39 of its stop-loss affordable CPC), so the strategy is adding to a cost that is already too high. Review whether the rank push needs up and down, or whether dynamic down only with the 100% adjustment from P-02 is enough. Strategy changes are the owner's call.
- **P-06 investigate, PLANNING_ONLY:** C-4001 Rest of Search is over band (1.25) with a 0% adjustment, so a modifier cannot lower it. Route to `amazon-revenue-per-click-bid-check` with keyword-level bids. If base bids drop by `d`, recompute P-01 so Top of Search does not fall with them: `(1.56) / (1 - d) - 1`.
- **P-07 investigate, PLANNING_ONLY:** C-4003 Product Pages needs an uncapped modifier of -4%, below the 0% floor. After P-04 and a second step to 0%, the remaining gap is a base-bid question: route to `amazon-revenue-per-click-bid-check`. The C-4003 off-Amazon re-pull does not change this.
- **C-4002 Rest of Search increase, BLOCKED:** 15 orders and 0.28 of stop-loss affordable qualify on evidence, but grinder days of supply (50) are below the 54-day gate. Unblocks when stock covers 54 days; then it also waits for P-02's 7-day check.
- **Insufficient data, PLANNING_ONLY:** C-4001 Product Pages (2 orders); C-4002 Product Pages (3 orders, increase needs 10); C-4003 Top of Search (5 orders) and Rest of Search (6 orders); every C-4004 placement (no placement above 30 clicks and 3 orders).
- **C-4005 brand defense, PLANNING_ONLY:** Top of Search at 0.31 of affordable is normal for branded search; no change requested.

## 6. Monitoring Plan

| Row | 3 days | 7 days | 14 days | Rollback |
|---|---|---|---|---|
| P-01 | Readback 56% | Top of Search CPC near $1.56 | Placement orders, RPC; campaign ACoS | Placement ACoS above 33% or campaign orders down 25% |
| P-02 | Readback 100%; impressions | CPC near $2.00; organic rank | ACoS vs 60% stop-loss | Campaign orders down 25% with ACoS not improved |
| P-04 | Readback 12%; impressions | CPC near $0.84; plan step 2 | Orders and ACoS | Campaign orders down 25% with ACoS not improved |
| P-05 | Readback Limit | Off Amazon spend share down | C-4001 orders | C-4001 orders down 25% with ACoS not improved |

No second step on any row before its 7-day check. Nothing was executed.

## 7. Missing Data / Next Pulls

1. C-4003 placement report including off-Amazon placements, or confirmation that it served none.
2. Keyword-level bids for C-4001 and C-4003 (for P-06 and P-07).
3. Organic rank history for "burr coffee grinder" (for P-02 monitoring).
4. Change history for modifiers and strategies in the last 30 days.
5. Business report total sales (TACoS).
