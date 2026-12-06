# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Thresholds**
   - Window, ad type, attribution-lag exclusion, reports used, missing data.
   - Click gate (full and clearly-irrelevant), spend gate, and pause gate per ASIN, with the formula and inputs.
   - Standalone mode: no live preflight, so nothing is `APPROVAL_READY`.

2. **Spend Summary**
   - Spend per bucket that sums to total spend.
   - True-waste dollar figure, with the break-even ACoS it depends on.
   - Strategic overspend reported separately from waste.

3. **Spend Classification Table**
   - Every search term with clicks, spend, orders, ACoS, bucket, protected flag, and reason.
   - Branded and own-ASIN terms in `brand defense`; launch terms in `launch support`; conquest terms in `strategic`; sub-threshold terms in `low-sample noise`.

4. **Action Rows**
   - Negative exact for single irrelevant terms; negative phrase only where blast radius is clean, with the covered terms listed.
   - Bid-down with current bid, step ratio, and proposed bid; `NEEDS_DATA` when the current bid is missing.
   - Pause only for a non-protected zero-order target past the click gate and the pause gate. `PT-1701-01` is past the pause gate but below the 56-click gate, so it is watched, not paused.
   - Any cut on a protected entity flagged `protected: yes` with the reason and owner confirmation.
   - Write-readiness status, approval text, preflight, readback, and 7/14-day monitoring per row.

5. **Blocked And Protected Cuts**
   - The `cheap yoga mat` phrase negative blocked because it covers `cheap yoga mat thick` (3 orders).
   - No negative or pause on brand, own-ASIN, or launch keywords.
   - No bid-down on auto targets whose excess comes from terms already being negated.

6. **Watchlist**
   - Low-sample terms with the click count at which to re-check.

7. **Monitoring Plan**
   - 7-day and 14-day checks with rollback rules.

8. **Missing Data / Next Pulls**
   - Organic rank for the launch, placement report, purchased-product report, total sales.
