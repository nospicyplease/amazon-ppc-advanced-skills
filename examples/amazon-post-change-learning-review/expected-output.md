# Expected Output

## 1. Data Coverage And Thresholds

- Account `example_us`, US, USD, Sponsored Products. Pulled 2026-11-23.
- Orders and sales are settled through 2026-11-20 (T-3). Clicks, impressions, and spend run through 2026-11-22 (T-1).
- Target ACoS 25%. Break-even ACoS: shears (B0SYNTH801) 50%, kneeler (B0SYNTH802) 45%, nozzle (B0SYNTH803) 40%.
- Windows: equal pre and post windows around the change day, which is in neither. 3 days: readback and delivery. 7 days: CPC and spend against `expected_cpc_after`. 14 days: outcome, only on settled days.
- Sample: 30 clicks and 3 orders in each window for any outcome verdict; 10 post-window orders before an increase can be `worked`.
- Noise: changes in orders, sales, or ACoS count above `1 / sqrt(min orders)`; changes in clicks, spend, or CPC count above `1 / sqrt(min clicks)`.
- Control: account totals minus the reviewed entities (about 19% of account spend). Orders and sales per day moved less than 2% in every window used, so the market does not explain any result below.
- Change log is complete since 2026-10-01 and lists no price, coupon, deal, listing, or stock change. Thanksgiving and Black Friday to Cyber Monday fall after the data.
- Standalone mode: no live connection, so no row is `APPROVAL_READY`. Confidence: high for CH-01, CH-02, CH-09; medium for CH-03, CH-04, CH-05.

## 2. Readback

| Change | Entity | Approved | Live (2026-11-23) | Readback |
|---|---|---|---|---|
| CH-01 | KW-7101 | 1.12 | 1.12 | `confirmed` |
| CH-02 | KW-7201 | 0.96 | 0.96 | `confirmed` |
| CH-03 | C-7003 budget | 39.00 | 39.00 | `confirmed` |
| CH-04 | KW-7301 | 0.84 | 0.84 | `confirmed` |
| CH-05 | NEG-7401 | enabled negative exact | enabled negative exact | `confirmed` |
| CH-06 | C-7005 Top of Search | 40% | 40% | `confirmed` |
| CH-07 | KW-7601 | 0.96 | 1.20 | `not_applied` (live equals the before value) |
| CH-08 | KW-7701 | 0.60 | 0.60 | `confirmed` |
| CH-09 | KW-7801 | 0.85, enabled | 0.85, enabled | `confirmed` |

## 3. Verdict Table

| Change | Entity | Type | Checkpoint | Pre vs post | Noise | Overlap or event | Verdict | Confidence |
|---|---|---|---|---|---|---|---|---|
| CH-01 | KW-7101 pruning shears | bid_decrease 1.60 > 1.12 | 14 days | Spend 630.00 > 418.00 (-33.7%); orders 42 > 40 (-4.8%); ACoS 50.0% > 34.8%; CPC 1.50 > 1.10 | Order 15.8%, click 5.1% | None | `worked` | High |
| CH-02 | KW-7201 garden kneeler | bid_increase 0.80 > 0.96 | 14 days | Spend 225.00 > 324.00 (+44.0%); sales 1620.00 > 1710.00 (+5.6%); incremental ACoS 110.0% | Order 16.7%, click 5.8% | None | `failed` | High |
| CH-03 | C-7003 budget | budget_increase 30.00 > 39.00 | 14 days | Spend 420.06 > 550.42; sales 2000.54 > 2294.29; incremental ACoS 44.4% | Order 10.0% | CH-04 applied 11-06 inside its post window | `inconclusive` | Medium |
| CH-04 | KW-7301 hose nozzle | bid_increase 0.70 > 0.84 | 14 days | Spend 210.00 > 319.20; sales 1040.00 > 1200.00; incremental ACoS 68.3% | Order 13.9% | CH-03 applied 11-03 inside its pre window | `inconclusive` | Medium |
| CH-05 | NEG-7401 in AG-7401 | add_negative_exact | 14 days | Term spend 52.80 > 0.00; ad group spend 420.00 > 365.00 (-13.1%); orders 21 > 21; ACoS 66.7% > 57.9% | Order 21.8%, click 5.3% | None | `worked` | Medium |
| CH-06 | C-7005 Top of Search | modifier_decrease 100% > 40% | 7 days | 3-day impressions per day -36%; 7-day CPC 2.00 > 1.40 (expected 1.40); 7-day orders 14 > 11 | Order 30.2% | 14-day read would include Thanksgiving | `needs more data` (only 8 settled post days) | n/a |
| CH-07 | KW-7601 garden shears | bid_decrease 1.20 > 0.96 | n/a | CPC 1.15 > 1.15 | n/a | n/a | `needs more data` (not applied) | n/a |
| CH-08 | KW-7701 kneeling pad for gardening | bid_increase 0.50 > 0.60 | 14 days | Clicks 25 > 31; orders 2 > 4; ACoS 13.3% > 10.0% | Order 70.7% | None | `needs more data` (pre window 25 clicks and 2 orders; post 4 orders, 10 needed for an increase) | n/a |
| CH-09 | KW-7801 garden kneeler seat | harvest_exact at 0.85 | 3 days | 0 impressions on all 7 post days while enabled | n/a | n/a | `failed` (delivery) | High |

Notes:

- CH-01: orders fell 4.8%, inside the 15.8% noise band, while spend fell 33.7%. Orders fell by less than spend, ACoS improved, and the rollback rule (orders down more than 40%) is far away. 7-day CPC 1.10 moved most of the way to the expected 1.05.
- CH-02: the extra 99.00 of spend bought 90.00 of extra sales. The sales rise (+5.6%) is inside its noise band, and incremental ACoS of 110.0% is above the 45% break-even, which meets the rollback rule. CPC rose to the expected 0.90, so the change worked as a mechanism and failed as an outcome.
- CH-08: the drop from 13.3% to 10.0% ACoS rests on 2 orders before and 4 after. One or two orders either way reverse it. This is not a win yet.

## 4. Overlaps And Bundle Reads

CH-03 (budget, 2026-11-03) and CH-04 (KW-7301 bid, 2026-11-06) are in the same campaign, C-7003, three days apart. Neither can be credited alone: the budget lift lets the keyword spend more, and the bid lift uses the budget.

Bundle read at campaign level, pre window before the first change (2026-10-20 to 2026-11-02), post window after the last change (2026-11-07 to 2026-11-20):

| Metric | Pre | Post | Change |
|---|---:|---:|---:|
| Spend | 420.06 | 574.38 | +36.7% |
| Orders | 100 | 116 | +16.0% (noise 10.0%) |
| Sales | 2000.54 | 2320.00 | +16.0% |
| ACoS | 21.0% | 24.8% | |
| Incremental ACoS | | 154.32 / 319.46 = 48.3% | |

Bundle `failed`: incremental ACoS of 48.3% is above the nozzle's 40% break-even. Revert the later change (CH-04) only, keep the budget, and re-read the budget once the revert has 14 settled days. The keyword-level read (68.3% incremental on KW-7301) points the same way but does not prove it on its own.

## 5. Follow-Up Rows

### F-01 extend KW-7101 (CH-01)

```text
row_id: F-01 | change_id: CH-01 | action_type: extend | write_readiness: APPROVAL_REQUIRED | verdict: worked | checkpoint: 14 days
reason: Bid-down worked and paid CPC is still 39% above affordable CPC on post-change data.
account: example_us | marketplace: US | ad_type: SP | campaign_id: C-7001 | ad_group_id: AG-7101 | entity_type: keyword | entity_id: KW-7101 | entity_text: pruning shears (exact) | change_type: bid_decrease
before_value: 1.60 | approved_value: 1.12 | live_value: 1.12 | readback_status: confirmed
post_rpc: 3.16 | post_affordable_cpc: 0.79 (3.16 x 25%) | post_cpc_to_affordable: 1.39
uncapped_value: 0.80 (original row's uncapped 0.98 is stale) | proposed_value: 0.80 | step_capped: no (cap 0.78 at 30% with 40 post orders)
pre_window: 2026-10-16..2026-10-29 | post_window: 2026-10-31..2026-11-13 | clicks 420 > 380 | spend 630.00 > 418.00 | orders 42 > 40 | sales 1260.00 > 1200.00 | acos 50.0% > 34.8%
control_change: under 2% | overlap_with: none | events_in_window: none | confidence: high
approval_text: Approve KW-7101 "pruning shears" exact in C-7001 / AG-7101 bid change from 1.12 to 0.80 after live preflight confirms the bid is still 1.12.
preflight_checks: live bid 1.12; keyword enabled; no other change in C-7001 since 2026-10-30; bidding strategy still dynamic down only.
readback_checks: bid reads 0.80 within 1 day.
monitoring_3d: impressions per day not down more than 60%.
monitoring_7d: average CPC moving toward 0.79 (1.10 x 0.80 / 1.12).
monitoring_14d: orders per day fell by less than spend per day, in percent; ACoS below 34.8%.
rollback: restore 1.12 if orders are down more than 40% with ACoS not improved at 14 days.
```

### F-02 revert KW-7201 (CH-02)

```text
row_id: F-02 | change_id: CH-02 | action_type: revert | write_readiness: APPROVAL_REQUIRED | verdict: failed | checkpoint: 14 days
reason: +44.0% spend bought +5.6% sales (inside noise); incremental ACoS 110.0% above 45% break-even. Rollback rule met.
account: example_us | marketplace: US | ad_type: SP | campaign_id: C-7002 | ad_group_id: AG-7201 | entity_type: keyword | entity_id: KW-7201 | entity_text: garden kneeler (exact) | change_type: bid_increase
before_value: 0.80 | approved_value: 0.96 | live_value: 0.96 | readback_status: confirmed | proposed_value: 0.80
pre_window: 2026-10-16..2026-10-29 | post_window: 2026-10-31..2026-11-13 | clicks 300 > 360 | spend 225.00 > 324.00 | orders 36 > 38 | sales 1620.00 > 1710.00 | incremental_acos: 110.0%
confidence: high
approval_text: Approve KW-7201 "garden kneeler" exact in C-7002 / AG-7201 bid change from 0.96 back to 0.80 after live preflight confirms the bid is still 0.96.
preflight_checks: live bid 0.96; keyword enabled; no other change in C-7002 since 2026-10-30.
readback_checks: bid reads 0.80 within 1 day.
monitoring_3d: impressions flowing.
monitoring_7d: CPC back near 0.75.
monitoring_14d: orders per day not down by more than spend per day, in percent.
rollback: if orders per day fall by more than spend per day, in percent, beyond noise, re-open the bid with amazon-revenue-per-click-bid-check instead of restoring 0.96.
```

### F-03 keep C-7003 budget (CH-03)

`PLANNING_ONLY`. Keep 39.00 while F-04 runs. Re-read the budget at campaign level once F-04 has 14 settled days, against the pre window 2026-10-20 to 2026-11-02. Do not raise or cut the budget before then.

### F-04 revert KW-7301 (CH-04)

```text
row_id: F-04 | change_id: CH-04 | action_type: revert | write_readiness: APPROVAL_REQUIRED | verdict: inconclusive (overlap with CH-03) | checkpoint: 14 days
reason: Later change of a failed bundle: C-7003 incremental ACoS 48.3% above the 40% break-even. Revert one variable at a time, the later one first.
account: example_us | marketplace: US | ad_type: SP | campaign_id: C-7003 | ad_group_id: AG-7301 | entity_type: keyword | entity_id: KW-7301 | entity_text: hose nozzle (exact) | change_type: bid_increase
before_value: 0.70 | approved_value: 0.84 | live_value: 0.84 | readback_status: confirmed | proposed_value: 0.70
overlap_with: CH-03 | confidence: medium
approval_text: Approve KW-7301 "hose nozzle" exact in C-7003 / AG-7301 bid change from 0.84 back to 0.70 after live preflight confirms the bid is still 0.84 and the campaign budget is still 39.00.
preflight_checks: live bid 0.84; live budget 39.00; no other change in C-7003 since 2026-11-06.
readback_checks: bid reads 0.70 within 1 day.
monitoring_3d: impressions flowing.
monitoring_7d: KW-7301 CPC near 0.70; campaign spend per day below 39.00 most days.
monitoring_14d: campaign incremental ACoS against the 2026-10-20..2026-11-02 baseline at or below 40%; if still above, the budget (CH-03) is next to review.
rollback: restore 0.84 if campaign orders fall by more than campaign spend, in percent, beyond noise.
```

### F-05 to F-09

| Row | Change | Action | Readiness | Detail |
|---|---|---|---|---|
| F-05 | CH-05 | `keep` | `PLANNING_ONLY` | The blocked term spent 0.00 after the change; ad group spend fell 13.1% with orders unchanged. Pull the AG-7401 search term report to confirm no covered converting term lost orders. |
| F-06 | CH-06 | `wait` | `PLANNING_ONLY` | 3-day and 7-day checks passed (impressions -36%, CPC at the expected 1.40). 14-day read: post 2026-11-13 to 2026-11-25 against pre 2026-10-30 to 2026-11-11 (13 days each, Thanksgiving dropped), earliest 2026-11-28. Read Black Friday to Cyber Monday separately. The rollback rule names campaign orders, so the read also needs C-7005 campaign daily totals, which are not in the files. The 7-day orders drop (-21.4%) is inside its 30.2% noise band. |
| F-07 | CH-07 | `investigate` | `PLANNING_ONLY` | The bid is still 1.20, so the change was never applied; unchanged CPC (1.15) agrees. Find why the approved row did not run. Do not re-apply the 21-day-old row: re-run `amazon-revenue-per-click-bid-check` on current data and approve the new row. |
| F-08 | CH-08 | `keep` and `wait` | `PLANNING_ONLY` | Refuse the push. 4 post orders and 2 pre orders cannot support a `worked` verdict or a second increase. At about 2 orders a week it needs about 5 more weeks to reach 10 post orders; re-check around 2026-12-12 with Black Friday to Cyber Monday excluded. No rollback rule is met, so keep 0.60. |
| F-09 | CH-09 | `investigate` | `PLANNING_ONLY` | C-7008 has a campaign negative phrase "kneeler seat" (added 2026-09-02) that blocks the query "garden kneeler seat", so the new exact keyword cannot serve. Do not revert the keyword. Route to `amazon-search-term-harvest-planner` for a delivery fix: either move the keyword to a campaign without the negative or narrow the negative, with a blast-radius check on what "kneeler seat" currently blocks. |

## 6. Lessons For The Next Review

| Lesson | Type | Evidence | What it changes | Confidence |
|---|---|---|---|---|
| L-01 Leave 14 settled days between changes in the same campaign. | Process | CH-03 and CH-04 three days apart in C-7003; neither can be credited. | `amazon-account-growth-operating-system` sequencing; budget planner and bid check should check recent changes in the campaign. | Confirmed |
| L-02 Read back every change within one day of execution. | Process | CH-07 approved but not applied, found 21 days later. | Execution step and live review readback. | Confirmed |
| L-03 Harvest preflight must include campaign-level negative phrases. | Process | CH-09 blocked by "kneeler seat" in C-7008. | `amazon-search-term-harvest-planner` current-negative check. | Confirmed |
| 30% bid-down on an exact keyword with 40 or more orders kept orders. | Single observation | CH-01 only | Nothing yet; watch for a second case. | Low |
| 20% bid-up on an exact keyword already at 13.9% ACoS bought clicks, not orders. | Single observation | CH-02 only | Nothing yet; watch for a second case. | Low |

No lessons from CH-03, CH-04, CH-06, CH-07, or CH-08.

## 7. Next Check Dates And Missing Data

- 2026-11-28: CH-06 14-day read (without Thanksgiving), with C-7005 campaign totals.
- Timing: F-02 and F-04 stop spend above break-even, so they go now; their 14-day windows will include Thanksgiving to Cyber Monday, so read their outcomes on a clean window after the peak. F-01 is an extend: apply it on or after 2026-12-01.
- 14 settled days after F-01, F-02, F-04 are applied and read back: their 14-day reads. F-04's read also re-opens CH-03.
- Around 2026-12-12: CH-08, if it has 10 post orders.
- Missing: C-7005 campaign daily totals (CH-06 rollback rule), AG-7401 search term report (covered converting terms), out-of-budget hours for C-7003, organic rank and total sales.
- Nothing here has been executed. Every revert and extend needs approval of its row ID, live preflight, readback, and its own 3, 7, and 14-day monitoring.
