# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Thresholds**
   - Window, Black Friday excluded, attribution lag, sources, missing data.
   - Target ACoS 25%, break-even ACoS per ASIN, the 24 oz price change.
   - Sample thresholds (30 clicks and 3 orders; 10 orders for increases), bands (above 1.10, below 0.85), step caps (30% down, 15% under 10 orders, 20% up).
   - Standalone mode: nothing is `APPROVAL_READY`.

2. **Bid Check Table**
   - All 10 targets with clicks, orders, RPC, average CPC, affordable CPC, break-even CPC, CPC vs affordable, and decision.

3. **Proposed Bid Changes**
   - K-01 $1.80 to $1.26 (uncapped $0.84, step-capped, more steps after the 7-day check).
   - K-07 $1.00 to $0.70 (uncapped $0.46, step-capped), plus an investigate row for up-and-down bidding and the +50% top-of-search adjustment.
   - K-03 $0.90 to $1.08 (uncapped $1.16, step-capped at +20%).
   - Each with current, uncapped, and proposed bid, expected CPC after, approval text, preflight, readback, and 3, 7, and 14-day monitoring.

4. **Held And Routed Targets**
   - K-02 inside the hold band.
   - K-04 low sample (18 clicks, 1 order).
   - K-05 zero orders on 120 clicks: routed to `amazon-wasted-spend-triage`, no $0 bid.
   - K-06 brand defense held.
   - K-08 launch inside its 60% stop-loss.
   - K-09 `NEEDS_DATA`: price changed in the window; 7 post-change days and 28 clicks are below the threshold; break-even now equals target.
   - K-10 bid-up `BLOCKED`: campaign out of budget 25 of 30 days; routed to `amazon-budget-reallocation-planner`.

5. **Investigate**
   - `C-3004` bidding strategy and top-of-search adjustment.

6. **Monitoring Plan**
   - 3, 7, and 14-day checks with rollback rules.

7. **Missing Data / Next Pulls**
   - K-09 re-pull with 14 post-change days, placement report, search term report for K-05, total sales, organic rank, change history.
