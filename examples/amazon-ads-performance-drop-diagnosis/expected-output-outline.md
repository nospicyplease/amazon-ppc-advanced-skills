# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Reliability And Actionability Gate**
   - Classify as `Actionable`, `Directional`, or `Non-actionable`.
   - State exact windows, ad type, ASIN scope, attribution caveats, missing competitor data, missing margin, and missing full bid history.
   - Explain whether bid/budget/placement recommendations are action-safe.

2. **Executive Verdict**
   - Say the break date can't be determined without daily data and dated change notes; the coupon expiry on May 5 is the only dated event.
   - Separate budget reduction, placement reduction, coupon expiry, and possible competitor factors.
   - Avoid claiming ads caused BSR deterioration unless total unit velocity and timing support the hypothesis.

3. **Drop Timeline**
   - Say the timeline can't be determined without daily campaign data, daily BSR, and dated change notes.
   - Compare the two window totals and list the control changes seen between them (budgets, Top of Search modifier, coupon).

4. **Impact Summary Table**
   - Compare baseline versus drop window using per-day values.
   - Include spend, orders, sales, ACoS, total units, revenue, and average BSR; say traffic and conversion can't be measured without clicks and sessions.

5. **Root-Cause Diagnosis**
   - Separate confirmed facts, likely causes, assumptions, and missing data.

6. **Biggest Losers**
   - Rank campaigns and ASINs by lost orders or sales per day.
   - Say placement and search-term losers can't be determined without the placement and search term reports.

7. **Rank, Impressions, And Share Read**
   - One row per keyword in `keyword-visibility.csv`: impressions, top-of-search impression share, sponsored rank, and organic rank, baseline against current, with the read and the cause it raises or lowers.
   - `alpha widget` and `compact widget`: ads visibility fell (supports the budget and Top of Search cut). `compact widget` also lost organic rank (8 to 19); the order of events cannot be determined from window medians.
   - `alpha widget for travel`: rank is `NEEDS_DATA` (2 checks); visibility is flat, so its order loss points at conversion.
   - `widget gift set`: sponsored rank `NEEDS_DATA` (not tracked); organic `>50` in both windows is no signal.
   - Split the order loss on the two main keywords into a traffic effect and a conversion effect; keep the coupon expiry open as a cause.
   - List the Search Term Impression Share report, Search Query Performance, and daily rank as `NEEDS_DATA`.

8. **BSR And Competitor Interpretation**
   - Treat BSR as a velocity signal.
   - Flag missing competitor context as a confidence limiter.

9. **Recommended Actions**
   - Keep budget increases blocked on the inventory gate even though organic rank slipped; a rank drop does not pass an action gate.
   - Restore or test budget/placement only where history supports qualified traffic.
   - Block budget increases on the inventory gate: days of supply 41 (A1) and 30 (A2) are below `max(45, lead time + 14)`; lead time is unknown.
   - Do not recommend broad pauses or negatives from partial data.
   - Mark any live write as approval-gated with preflight and readback.

10. **Verification Plan**
   - Include 3-day, 7-day, and 14-day monitoring thresholds.
