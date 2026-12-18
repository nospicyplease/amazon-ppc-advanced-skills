# Expected Output

This is the expected output for the synthetic example in this folder. It is written by hand to show the target shape, not a live run.

## 1. Data Coverage And Thresholds

- Scope: `example_us`, US, Sponsored Products, USD. Mode: standalone, read-only. No Amazon Ads change was made.
- Ad window: 2026-10-11 to 2026-11-09 (30 complete days), pulled 2026-11-12, so it ends at T-3. No peak event and no price change in the window.
- Promise source: the operator's rank tracker export, search page, standard delivery promise, checks at 10:00 local time.
- Promise coverage: six ZIP codes in six regions (10001, 30301, 60601, 75201, 90001, 98101); five check days; latest checks 2026-11-03, 11-06, and 11-09; earlier checks 2026-10-20 and 10-27; 7 or 8 competitor promises read on every check. "beach chair" was checked in two ZIP codes only.
- Ad data: 7 keywords in 5 campaigns. Spend $1,403.00, sales $7,398.00, ACoS 19.0%, 1,680 clicks, 147 orders.
- Target ACoS: 30%. Break-even ACoS: chair 40%, table 45%, lantern 35%, cot 40%.
- Thresholds: a ZIP code is `faster` at 2 or more days ahead of the field median and `slower` at 2 or more behind. A regional gap is a ZIP code 3 or more days behind our own median. A change is a move of 2 or more days in our median.
- Test steps: `delivery_pullback` at most 15% with 30 clicks and 3 orders; `delivery_test_up` at most 10% with 10 orders, CPC not above 110% of affordable CPC, no budget cap, inventory above the gate. Both apply only when the promise changed inside the ad window with fewer than 14 settled days after it.
- Missing: cot stock by region, daily keyword performance, a second check time, total sales.
- Sponsored Products has no delivery-speed or location setting. Nothing below targets or excludes a region.
- Confidence: medium on the two bid steps (clear promise change on all six ZIP codes, enough orders, but no post-change conversion data yet); high that the cot has a West Coast gap; low on anything held.

## 2. Delivery Position Table

| ASIN | Keyword | Our median days | Field median days | Faster / level / slower | Slowest ZIP | Position | Change | Decision |
|---|---|---:|---:|---|---|---|---|---|
| B0SYNTH501 chair | camp chair (K-5101) | 2 | 5 | 6 / 0 / 0 | none | `advantage` | `stable` | Prioritize for the bid check (D-04) |
| B0SYNTH501 chair | beach chair (K-5103) | 2 | 4 | 2 ZIP codes only | n/a | not classified | n/a | `NEEDS_DATA` (D-07) |
| B0SYNTH502 table | folding camp table (K-5201) | 9 | 4 | 0 / 0 / 6 | all at 9 | `disadvantage` | `worsened`, 3 to 9 days, first seen 2026-11-03 | Pullback (D-01) |
| B0SYNTH502 table | fernhollow camp table (K-5202) | 9 | 5 | 0 / 0 / 6 | all at 9 | `disadvantage` | `worsened`, first seen 2026-11-03 | Hold, brand defense (D-05) |
| B0SYNTH503 lantern | camping lantern (K-5301) | 2 | 4 | 6 / 0 / 0 | none | `advantage` | `improved`, 6 to 2 days, first seen 2026-11-03 | Test up (D-02) |
| B0SYNTH503 lantern | led camping lantern (K-5302) | 2 | 4 | 6 / 0 / 0 | none | `advantage` | `improved`, first seen 2026-11-03 | Hold, 6 orders (D-06) |
| B0SYNTH504 cot | camp cot (K-5401) | 2 | 5 | 4 / 0 / 2 | 90001 and 98101 at 8 | `regional_gap` | `stable` | Inventory first (D-03) |

The table and lantern changes happened between the 2026-10-27 and 2026-11-03 checks, which matches the fulfilment changes the operator reported for 2026-11-02. Settled days after the change: 7.

## 3. Proposed Bid Test Steps

| Row | Keyword | Current bid | Proposed bid | Change | Clicks | Orders | Avg CPC | RPC | Affordable CPC | CPC vs affordable |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| D-01 | K-5201 folding camp table | $1.20 | $1.02 | -15% | 300 | 18 | $1.10 | $3.60 | $1.08 | 1.02 |
| D-02 | K-5301 camping lantern | $1.00 | $1.10 | +10% | 300 | 30 | $0.80 | $2.80 | $0.84 | 0.95 |

Both keywords sit in the hold band of the ordinary bid check (0.85 to 1.10). The revenue per click behind that reading covers 23 days of the old promise and 7 days of the new one, so it is stale in the direction of the change. That is the reason for one small step now. No conversion change is forecast; the 7-day check measures it.

### Action Rows

```text
row_id: D-01
action_type: delivery_pullback
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
reason: Promise for B0SYNTH502 went from 3 to 9 days in all six ZIP codes (field median 4) between 2026-10-27 and 2026-11-03; 7 settled days after the change, so the 30-day revenue per click mostly reflects the faster promise.
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-5002 | ad_group_id: AG-5002 | keyword_or_target_id: K-5201 | keyword_text: folding camp table | match_type: exact | asin: B0SYNTH502
promise_source: operator rank tracker export | zips_checked: 6 | regions_checked: 6 | check_days: 5 (3 latest) | competitors_read_min: 7
our_median_days: 9 | field_median_days: 4 | zips_faster: 0 | zips_level: 0 | zips_slower: 6 | slowest_zip: all | slowest_zip_days: 9
position: disadvantage | gap_status: n/a | change: worsened | change_date: 2026-11-03 (after 2026-10-27) | settled_days_after_change: 7 | event_date: n/a
current_bid: 1.20 | proposed_bid: 1.02 | bid_change_pct: -15% | step_capped: yes
clicks: 300 | spend: 330.00 | orders: 18 | sales: 1080.00 | cvr: 6.0% | acos: 30.6% | rpc: 3.60 | avg_cpc: 1.10 | affordable_cpc: 1.08 | break_even_cpc: 1.62 | cpc_to_affordable: 1.02
budget_capped: no | inventory_gate_result: n/a (decrease)
risk: Lower impression share on the main table keyword while the promise is slow. Organic rank may soften; this row does not claim it will.
confidence: medium
approval_text: "Approve D-01: lower K-5201 bid from $1.20 to $1.02 in C-5002 / AG-5002."
preflight_checks: Current bid is $1.20; keyword enabled; a promise check from the last 24 hours still shows 7 or more days in at least four of six ZIP codes; no other pending change on K-5201.
readback_checks: Bid reads $1.02 after the write.
monitoring_3d: Readback holds; clicks and CPC down; promise unchanged.
monitoring_7d: CVR and RPC on days from 2026-11-03 against 2026-10-11 to 2026-11-02; extend if fewer than 30 post-change clicks.
monitoring_14d: Hand K-5201 to amazon-revenue-per-click-bid-check on post-change days; close the row.
rollback: When the promise is back at 4 days or fewer on two consecutive check days (the FBA inbound is expected 2026-11-20), restore $1.20.

row_id: D-02
action_type: delivery_test_up
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
reason: Promise for B0SYNTH503 went from 6 to 2 days in all six ZIP codes (field median 4) between 2026-10-27 and 2026-11-03; 7 settled days after the change, so the 30-day revenue per click mostly reflects the slower promise.
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-5004 | ad_group_id: AG-5004 | keyword_or_target_id: K-5301 | keyword_text: camping lantern | match_type: exact | asin: B0SYNTH503
promise_source: operator rank tracker export | zips_checked: 6 | regions_checked: 6 | check_days: 5 (3 latest) | competitors_read_min: 7
our_median_days: 2 | field_median_days: 4 | zips_faster: 6 | zips_level: 0 | zips_slower: 0 | slowest_zip: none | slowest_zip_days: 2
position: advantage | gap_status: n/a | change: improved | change_date: 2026-11-03 (after 2026-10-27) | settled_days_after_change: 7 | event_date: n/a
current_bid: 1.00 | proposed_bid: 1.10 | bid_change_pct: +10% | step_capped: yes
clicks: 300 | spend: 240.00 | orders: 30 | sales: 840.00 | cvr: 10.0% | acos: 28.6% | rpc: 2.80 | avg_cpc: 0.80 | affordable_cpc: 0.84 | break_even_cpc: 0.98 | cpc_to_affordable: 0.95
budget_capped: no (3 of 30 days) | inventory_gate_result: pass (80 days of supply, gate 45)
risk: If conversion does not improve, CPC moves above affordable CPC. The step is small and reverses at the 7-day check.
confidence: medium
approval_text: "Approve D-02: raise K-5301 bid from $1.00 to $1.10 in C-5004 / AG-5004."
preflight_checks: Current bid is $1.00; keyword enabled; a promise check from the last 24 hours still shows 2 or more days ahead of the field in at least four of six ZIP codes; campaign not out of budget in the last 7 days; days of supply still above 45.
readback_checks: Bid reads $1.10 after the write.
monitoring_3d: Readback holds; impressions and clicks up; CPC at or below $0.92; promise unchanged.
monitoring_7d: CVR and RPC on days from 2026-11-03 against 2026-10-11 to 2026-11-02; extend if fewer than 30 post-change clicks.
monitoring_14d: Hand K-5301 to amazon-revenue-per-click-bid-check on post-change days; close the row.
rollback: Restore $1.00 when the advantage is lost on two consecutive check days, or when CPC is above 110% of affordable CPC measured on post-change days.
```

## 4. Regional Gaps And Inventory

| Row | ASIN | Finding | What to check | Closes when |
|---|---|---|---|---|
| D-03 | B0SYNTH504 cot | 8 days in 90001 (Southwest) and 98101 (Northwest); 2 days in the other four regions; field median 5 everywhere. Our slowest ZIP codes are 6 days behind our own median. Stable across all five check days. | FBA stock by region or fulfilment center; inbound shipments and their destination; whether a West Coast placement is possible. | Both ZIP codes are within 2 days of our median on two consecutive check days. |

- Sponsored Products cannot stop showing the cot ad on the West Coast. There is no location or delivery-speed setting, and none is proposed here.
- K-5401 "camp cot" has CPC at 0.58 of affordable CPC with 18 orders, so the bid check would call it an increase candidate. A national increase would also buy more West Coast clicks at an 8-day promise against a 5-day field. `D-03` is `inventory_investigate`, `PLANNING_ONLY`; increases on K-5401 are `BLOCKED` while the gap is open.
- The gap is `open`: the two West Coast ZIP codes are 6 days behind our own median and 3 days behind the field. If the operator confirms that stock placement cannot be changed, it becomes `standing`, the row turns into a `hold`, and K-5401 goes to `amazon-revenue-per-click-bid-check`. That confirmation has not been given.
- If the operator wants a regional ads lever, that sits outside Sponsored Products (for example Amazon DSP location controls) and is a separate `investigate` question for someone with that access.
- Table (B0SYNTH502): this is not a regional gap. Every ZIP code moved to 9 days when the offer became merchant fulfilled. The fix is the FBA inbound expected 2026-11-20, which is also the trigger for the D-01 rollback. Check the merchant shipping template in the meantime.

## 5. Held, Blocked, And Routed

| Row | Keyword | Action | Readiness | Why | Unblocks when |
|---|---|---|---|---|---|
| D-04 | K-5101 camp chair | `prioritize` | `PLANNING_ONLY` | Stable `advantage` (2 days against 5, all six ZIP codes, all five check days). The advantage is already in its revenue per click, so there is no delivery step. CPC is 0.75 of affordable with 40 orders. | Route to `amazon-revenue-per-click-bid-check` as the first increase candidate. |
| D-05 | K-5202 fernhollow camp table | `hold` | `PLANNING_ONLY` | Brand defense. The promise worsened here too, but CPC is 0.11 of affordable and shoppers searching the brand are the least likely to be lost to a competitor ad. | Owner states a reason and confirms. |
| D-06 | K-5302 led camping lantern | `hold` | `PLANNING_ONLY` | `advantage` and `improved`, but 6 orders; an increase needs 10. | 10 orders, or 14 settled days after the change for the bid check. |
| D-07 | K-5103 beach chair | `investigate` | `NEEDS_DATA` | Field checked in two ZIP codes (10001, 60601). A position needs three regions. | Add checks in at least one more region; four more would show a regional gap. |

## 6. Monitoring Plan

- Promise re-checks: same six ZIP codes at 10:00 local time, at least on days 3, 7, and 14 after any approved write. Add a second daily check time to see the order cutoff effect.
- D-01 and D-02: 3, 7, and 14-day checks as written in the rows. At 14 settled days after the change (a window ending 2026-11-16 or later) both keywords go to `amazon-revenue-per-click-bid-check` on post-change days.
- D-01 rollback trigger: promise back at 4 days or fewer on two consecutive check days.
- D-02 rollback trigger: advantage lost on two consecutive check days, or CPC above 110% of affordable CPC on post-change days.
- D-03: re-check the two West Coast ZIP codes after each inbound shipment is received.
- No second step on K-5201 or K-5301 before their 7-day check.

## 7. Missing Data / Next Pulls

- Cot stock by region or fulfilment center, and inbound shipment destinations.
- Daily keyword performance for K-5201 and K-5301, to measure conversion before and after 2026-11-02.
- A second check time each day.
- Field promises for "beach chair" in four more regions.
- Business report / total sales, if TACoS matters to the decision.
