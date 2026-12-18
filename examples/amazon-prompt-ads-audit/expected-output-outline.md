# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Thresholds**
   - US, window, Thanksgiving and Black Friday to Cyber Monday excluded, T-3 end, every day billed (after 25 March 2026).
   - Sources and attribution: Prompts report 7-day; SP campaign rows 7-day; SB campaign row 14-day.
   - Reconciliation: C-5001 to C-5003 pass; C-5004 share of spend and clicks only (attribution differs); C-5005 `NEEDS_DATA` (no campaign row).
   - Target ACoS 30%, break-even per ASIN, baseline CVRs, zero-order gates, pause rules, no pooling.
   - Standalone mode: nothing is `APPROVAL_READY`.

2. **Prompt Cost Summary**
   - Reconciled prompt spend $332.10 of $3,840.00 (8.6%); C-5005's $73.50 unreconciled.
   - C-5001 prompts earn $2.18 per click against $3.62 for the rest of the campaign; C-5002 $0.95 against $1.57.
   - Prompt spend is not added on top of campaign spend. All prompts: 552 clicks, $405.60, 23 orders, $750.00 (sums of the prompt rows).

3. **Prompt Table**
   - All 10 prompts with clicks, orders, CVR, CPC, RPC, affordable CPC, ACoS, decision.

4. **Proposed Pauses**
   - A-02: pause "Is this lantern waterproof enough for heavy rain?" (C-5001): 60 clicks, 0 orders, $48.00; both gates pass and spend is above 2x target CPA.
   - A-06: pause "What's the difference between red light and white light mode?" (C-5002): 80 clicks, 4 orders, ACoS 60.0% above 40% break-even. Medium confidence.
   - Each with approval text, preflight, readback, and 3, 7, and 14-day monitoring.

5. **Kept, Held, And Routed**
   - The request to switch prompts off for every campaign: Amazon documents no campaign-level opt-out and no prompt bid; only individual prompts can be paused, and most prompts do not qualify.
   - A-01 keep the battery prompt (CPC 0.67 of affordable).
   - Holds (`BLOCKED` for the requested pause, except brand defense): "Can it charge my phone?" and "Are these lights bright enough to read by?" (2 orders each); "How does this compare..." (12 clicks); "running at night" (25 clicks below the 50-click gate); "cloudy days" (30 clicks below 34); SB "backyard party" (1 order); brand "warranty" (brand defense).
   - A-05 investigate the lantern listing: two prompts ask about heavy rain and phone charging, which the listing says the lantern cannot do.
   - A-08 investigate C-5002: the rest of the campaign is at 44.2% ACoS, above 40% break-even; route to `amazon-revenue-per-click-bid-check` and `amazon-wasted-spend-triage`.

6. **Monitoring Plan**
   - 3, 7, and 14-day checks, including a check for reworded prompts.

7. **Missing Data / Next Pulls**
   - C-5005 campaign row, 7-day SB campaign report, prompt history download before legacy report pages close, change history, total sales.
