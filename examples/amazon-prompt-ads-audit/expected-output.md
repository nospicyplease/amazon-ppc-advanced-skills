# Expected Output

This is the expected output for the synthetic example in this folder. It is written by hand to show the target shape, not a live run.

## 1. Data Coverage And Thresholds

- Scope: `example_us`, US, USD. Sponsored Products and one Sponsored Brands campaign. Mode: standalone, read-only. No Amazon Ads change was made.
- Window: 2026-10-27 to 2026-11-25 (30 complete days), pulled 2026-12-06. Ends before Thanksgiving and Black Friday to Cyber Monday. Every day is after 25 March 2026, so every prompt click was billed.
- Sources: Prompts report (10 prompts, 5 campaigns, 7-day attribution), campaign report (4 campaigns; Sponsored Products 7-day, Sponsored Brands 14-day), account context (target ACoS, prices, margins, listing facts, roles).
- Reconciliation: C-5001, C-5002, and C-5003 prompt totals sit inside their campaign totals, so prompt spend is part of campaign spend and is compared with the rest of the campaign, not added to it. C-5004 is compared on spend and clicks only, because its campaign row uses 14-day attribution. C-5005 is missing from the campaign report: `NEEDS_DATA` for its share and comparison.
- Target ACoS 30%. Break-even ACoS: lantern 45%, headlamp 40%, string lights 50%.
- Pause rules: zero orders needs both zero-order gates and spend at or above 2x target CPA; 1-2 orders is a hold; 3 or more orders needs 30 clicks and ACoS above break-even. Each prompt is judged alone; no pooling.
- Baseline CVR: lantern 10.0%, headlamp 6.0%, string lights 9.08% (account non-brand SP, because C-5005 has no campaign row).
- Confidence: high on A-02 (past both gates), medium on A-06 (4 orders), low on everything held.

## 2. Prompt Cost Summary

| Campaign | Prompt clicks | Prompt spend | Share of campaign spend | Prompt CVR / RPC / ACoS | Rest of campaign CVR / RPC / ACoS |
|---|---:|---:|---:|---|---|
| C-5001 SP-LANTERN-EXACT | 257 | $191.60 | 7.1% | 6.2% / $2.18 / 34.2% | 10.4% / $3.62 / 25.2% |
| C-5002 SP-HEADLAMP-AUTO | 105 | $77.50 | 12.3% | 3.8% / $0.95 / 77.5% | 6.3% / $1.57 / 44.2% |
| C-5003 SP-LANTERN-BRAND | 40 | $18.00 | 12.0% | 0.0% / $0.00 / n/a | 17.3% / $6.06 / 8.4% |
| C-5004 SB-BRINDLECOVE-STORE | 50 | $45.00 | 12.5% | 2.0% / $0.60 / 150.0% (7-day) | NEEDS_DATA (campaign row is 14-day) |
| C-5005 SP-STRINGLIGHTS-PAT | 100 | $73.50 | NEEDS_DATA | 2.0% / $0.60 / 122.5% | NEEDS_DATA (no campaign row) |
| Reconciled total (C-5001 to C-5004) | 452 | $332.10 | 8.6% of $3,840.00 | | |

What the prompts cost: $405.60 in the window across all five campaigns, $332.10 of it confirmed inside campaign spend. In both Sponsored Products campaigns that can be compared, a prompt click earns about 60% of what other clicks in the same campaign earn ($2.18 against $3.62; $0.95 against $1.57). That is a finding, not a reason to pause every prompt: one prompt carries most of the lantern campaign's prompt orders at a good ACoS.

## 3. Prompt Table

| Campaign | Prompt | Clicks | Orders | CVR | Avg CPC | RPC | Affordable CPC | ACoS | Decision |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| C-5001 | How long does the battery last on a single charge? | 140 | 14 | 10.0% | $0.70 | $3.50 | $1.05 | 20.0% | Keep (A-01) |
| C-5001 | Is this lantern waterproof enough for heavy rain? | 60 | 0 | 0.0% | $0.80 | $0.00 | n/a | n/a | Pause (A-02) + listing (A-05) |
| C-5001 | Can it charge my phone? | 45 | 2 | 4.4% | $0.80 | $1.56 | $0.47 | 51.4% | Hold, 2 orders (A-03) + listing (A-05) |
| C-5001 | How does this compare with other camping lanterns? | 12 | 0 | 0.0% | $0.80 | $0.00 | n/a | n/a | Hold, low sample (A-04) |
| C-5002 | What's the difference between red light and white light mode? | 80 | 4 | 5.0% | $0.75 | $1.25 | $0.38 | 60.0% | Pause (A-06) |
| C-5002 | Which headlamp is best for running at night? | 25 | 0 | 0.0% | $0.70 | $0.00 | n/a | n/a | Hold, below 50-click gate (A-07) |
| C-5003 | Does Brindlecove offer a warranty? | 40 | 0 | 0.0% | $0.45 | $0.00 | n/a | n/a | Hold, brand defense (A-09) |
| C-5004 (SB) | Show me lighting for a backyard party | 50 | 1 | 2.0% | $0.90 | $0.60 | $0.18 | 150.0% | Hold, 1 order (A-10) |
| C-5005 | Are these lights bright enough to read by? | 70 | 2 | 2.9% | $0.75 | $0.86 | $0.26 | 87.5% | Hold, 2 orders (A-11) |
| C-5005 | Will the solar panel charge on cloudy days? | 30 | 0 | 0.0% | $0.70 | $0.00 | n/a | n/a | Hold, below 34-click gate (A-12) |

## 4. Proposed Pauses

```text
row_id: A-02
action_type: pause_prompt
write_readiness: APPROVAL_REQUIRED
role: scale | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-5001 | campaign_name: SP-LANTERN-EXACT | ad_group_id: AG-5101 | advertised_asin: B0SYNTH401
prompt_text: "Is this lantern waterproof enough for heavy rain?"
current_state: missing (the report has no state column; preflight confirms enabled) | proposed_state: paused
clicks: 60 | spend: 48.00 | orders: 0 | sales: 0.00 | cvr: 0.0% | acos: n/a | rpc: 0.00 | avg_cpc: 0.80 | affordable_cpc: n/a | break_even_cpc: n/a | cpc_to_affordable: n/a
baseline_cvr: 10.0% (B0SYNTH401, non-brand SP)
zero_order_gates: clicks 60 >= 30; spend $48.00 >= $15.75 (1.5 x $10.50 target CPA)
gate_passed: zero-order pause (spend $48.00 >= $21.00, 2x target CPA)
campaign_prompt_spend_share: 7.1% | prompt_rpc_vs_rest: 0.00 ($0.00 against $3.62)
reason: 60 clicks and no orders, past both gates. The listing rates the lantern IPX4 (splash-resistant, not for heavy rain), so shoppers who click to ask this are told no.
risk: Small. About $48 per 30 days stops on this prompt; Amazon may show a reworded prompt on the same question.
confidence: high
approval_text: Approve A-02: pause the prompt "Is this lantern waterproof enough for heavy rain?" in C-5001 SP-LANTERN-EXACT, ad group AG-5101, ad for B0SYNTH401.
preflight_checks: Prompts tab for AG-5101 shows this exact prompt text, enabled, on the B0SYNTH401 ad; C-5001 enabled.
readback_checks: The prompt shows paused in the Prompts tab or API.
monitoring_3d: Readback confirmed.
monitoring_7d: No new clicks on the prompt; C-5001 spend and orders.
monitoring_14d: Prompts tab checked for a reworded heavy-rain or waterproof prompt; C-5001 RPC and ACoS versus the window.
rollback: Re-enable the prompt (if the console allows it) if C-5001 orders fall more than 25% with ACoS not improved.
```

```text
row_id: A-06
action_type: pause_prompt
write_readiness: APPROVAL_REQUIRED
role: discovery | protected: no
account: example_us | marketplace: US | ad_type: SP
campaign_id: C-5002 | campaign_name: SP-HEADLAMP-AUTO | ad_group_id: AG-5201 | advertised_asin: B0SYNTH402
prompt_text: "What's the difference between red light and white light mode?"
current_state: missing (the report has no state column; preflight confirms enabled) | proposed_state: paused
clicks: 80 | spend: 60.00 | orders: 4 | sales: 100.00 | cvr: 5.0% | acos: 60.0% | rpc: 1.25 | avg_cpc: 0.75 | affordable_cpc: 0.38 | break_even_cpc: 0.50 | cpc_to_affordable: 2.00
baseline_cvr: n/a (has orders)
zero_order_gates: n/a
gate_passed: efficiency pause (80 clicks >= 30, 4 orders >= 3, ACoS 60.0% above 40% break-even)
campaign_prompt_spend_share: 12.3% | prompt_rpc_vs_rest: 0.80 ($1.25 against $1.57)
reason: Each click costs $0.75 and earns $1.25 in sales, which leaves $0.50 of margin before ads; every click loses about $0.25. There is no prompt bid to lower, so the choices are keep or pause.
risk: 4 orders in 30 days are lost unless those shoppers buy through other ads. With 4 orders the RPC is uncertain (about +/-50%); even at +50% the prompt would only reach break-even.
confidence: medium
approval_text: Approve A-06: pause the prompt "What's the difference between red light and white light mode?" in C-5002 SP-HEADLAMP-AUTO, ad group AG-5201, ad for B0SYNTH402.
preflight_checks: Prompts tab for AG-5201 shows this exact prompt text, enabled, on the B0SYNTH402 ad; C-5002 enabled.
readback_checks: The prompt shows paused in the Prompts tab or API.
monitoring_3d: Readback confirmed.
monitoring_7d: No new clicks on the prompt; C-5002 spend and orders.
monitoring_14d: Prompts tab checked for a reworded light-mode prompt; C-5002 orders, RPC, and ACoS versus the window.
rollback: Re-enable the prompt (if the console allows it) if C-5002 orders fall more than 25% with ACoS not improved.
```

If neither pause moves clicks elsewhere, the two save about $108 per 30 days and give up about 4 orders ($100 in sales). Most of the saving will be spent on other clicks in the same campaigns, because budgets do not change.

## 5. Kept, Held, And Routed

- **Switching prompts off for every campaign: not possible as asked, and not supported by the data.** Amazon documents no campaign-level or account-level prompt opt-out and no prompt bid as of December 2026; the only documented control is pausing one prompt at a time. And the data does not say every prompt loses money: the battery prompt earns $3.50 a click at 20.0% ACoS and carries 14 of C-5001's 16 prompt orders.
- Holds below are `BLOCKED` because the user asked to switch every prompt off and these prompts fail a pause gate. The brand-defense hold stays `PLANNING_ONLY`, because the user asked to leave brand defense alone.
- **A-01 keep, PLANNING_ONLY:** "How long does the battery last on a single charge?" (C-5001): CPC $0.70 against $1.05 affordable (0.67).
- **A-03 hold, BLOCKED for the requested pause:** "Can it charge my phone?" (C-5001): ACoS 51.4% is above break-even, but 2 orders block a pause. Re-check when it reaches 3 orders or its 30-day result settles.
- **A-04 hold, BLOCKED for the requested pause:** "How does this compare with other camping lanterns?" (C-5001): 12 clicks, $9.60; below the 30-click and $15.75 gates.
- **A-07 hold, BLOCKED for the requested pause:** "Which headlamp is best for running at night?" (C-5002): 25 clicks against a 50-click gate at 6.0% baseline CVR. The listing says walking and camping, not running, but relevance is not clear enough to use the lower gate.
- **A-09 hold, PLANNING_ONLY:** "Does Brindlecove offer a warranty?" (C-5003, brand defense): 40 clicks, no orders, $18.00. Protected, and spend is below the $21.00 pause line anyway. Owner's call; re-check at 14 days.
- **A-10 hold, BLOCKED for the requested pause:** "Show me lighting for a backyard party" (C-5004, Sponsored Brands): 1 order. No ASIN or price, so target CPA is `missing`; the rest-of-campaign comparison is `NEEDS_DATA` until a 7-day campaign report is pulled.
- **A-11 hold, BLOCKED for the requested pause:** "Are these lights bright enough to read by?" (C-5005): 87.5% ACoS but 2 orders.
- **A-12 hold, BLOCKED for the requested pause:** "Will the solar panel charge on cloudy days?" (C-5005): 30 clicks against a 34-click gate; $21.00 passes the spend gates. Re-check at 34 clicks.
- **A-05 investigate, PLANNING_ONLY:** lantern listing (B0SYNTH401). Two prompts ask whether it survives heavy rain and charges a phone; the listing says it does neither. Amazon writes prompts from listing content, so review the bullets and images that mention weather and power, and check returns for "not as described".
- **A-08 investigate, PLANNING_ONLY:** C-5002 as a whole. The rest of the campaign runs at 44.2% ACoS, above the 40% break-even, so the problem is wider than prompts. Route bids to `amazon-revenue-per-click-bid-check` and search terms to `amazon-wasted-spend-triage`.
- **C-5005 comparison, NEEDS_DATA:** re-export the campaign report without the budget-change filter.

## 6. Monitoring Plan

| Row | 3 days | 7 days | 14 days | Rollback |
|---|---|---|---|---|
| A-02 | Readback paused | No new prompt clicks; C-5001 spend and orders | Reworded prompt check; C-5001 RPC and ACoS | C-5001 orders down 25% with ACoS not improved |
| A-06 | Readback paused | No new prompt clicks; C-5002 spend and orders | Reworded prompt check; C-5002 RPC and ACoS | C-5002 orders down 25% with ACoS not improved |

Re-run this audit in 30 days on a fresh Prompts report for the held prompts. Nothing was executed.

## 7. Missing Data / Next Pulls

1. C-5005 campaign report row for the same window.
2. C-5004 campaign report with 7-day attribution, and the price of the product the Brand Store ad leads to.
3. Prompt history: download the Prompts report for every month since 25 March 2026 before the legacy report pages close (announced for 31 January 2027), because unified reporting does not carry it yet.
4. Change history for the window.
5. Business report total sales (TACoS).
