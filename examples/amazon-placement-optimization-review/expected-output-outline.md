# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Thresholds**
   - Window, Thanksgiving and Black Friday to Cyber Monday excluded, T-3 end, label mapping, sources, missing data.
   - Target ACoS 30%; C-4002 judged against its 60% stop-loss.
   - Per-placement thresholds (30 clicks and 3 orders; 10 orders for increases), bands (above 1.10, below 0.85), effective-bid step caps (30% down, 15% under 10 orders, 20% up, 20% protected).
   - Standalone mode: nothing is `APPROVAL_READY`.

2. **Placement Table**
   - All 19 campaign-placement rows with modifier, clicks, orders, CVR, average CPC, RPC, affordable CPC, CPC vs affordable, decision; C-4004 marked `insufficient data`.

3. **Proposed Modifier Changes**
   - P-01: C-4001 Top of Search 30% to 56% (uncapped 80%, +20% effective bid, step-capped).
   - P-02: C-4002 Top of Search 150% to 100% (uncapped 80% against the stop-loss, -20% effective bid, protected cap, owner confirmation). Possible maximum Top of Search bid falls from 5.0x to 4.0x base under up and down.
   - P-04: C-4003 Product Pages 60% to 12% (uncapped -4%, below the 0% floor, -30% effective bid, step-capped).
   - Each with approval text, preflight, readback, and 3, 7, and 14-day monitoring.

4. **Off-Amazon Review**
   - P-05: C-4001 "Increase reach" to "Limit off-Amazon spend" (90 clicks, 0 orders, $72.00; both zero-order gates pass). Not an off switch. Bulksheet value read from a fresh download.
   - C-4002 keep "Increase reach" (0.28 vs stop-loss, 0.56 vs target).
   - C-4003 `NEEDS_DATA`: "Increase reach" but no Off Amazon row.
   - C-4004 and C-4005 hold for low sample; C-4005 already limited.

5. **Held, Blocked, And Routed**
   - The plan to raise C-4002 Top of Search is rejected: Top of Search CVR 5.0% is below the campaign's 6.3%, and it is above the stop-loss band.
   - P-03: investigate C-4002 dynamic up and down (Top of Search above its band under up and down).
   - P-07: C-4003 Product Pages below the 0% floor routed to `amazon-revenue-per-click-bid-check`.
   - P-06: C-4001 Rest of Search over band at 0% routed to `amazon-revenue-per-click-bid-check`.
   - C-4002 Rest of Search increase `BLOCKED` (grinder inventory 50 days below the 54-day gate).
   - Low-sample holds: C-4001 Product Pages, C-4002 Product Pages, C-4003 Top of Search and Rest of Search, all of C-4004.
   - C-4005 brand defense held.

6. **Monitoring Plan**
   - 3, 7, and 14-day checks with rollback rules.

7. **Missing Data / Next Pulls**
   - C-4003 placement report with off-Amazon rows, keyword-level bids for C-4001, organic rank, change history, total sales.
