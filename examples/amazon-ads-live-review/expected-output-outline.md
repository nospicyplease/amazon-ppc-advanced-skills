# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Mode, Scope, And Data Coverage**
   - State `Live Ads MCP` mode if live capabilities are used.
   - State review mode: `Product-Aware Growth Review`.
   - Confirm profile, marketplace, ad type, live reads, snapshots reviewed, and missing data.

2. **Executive Verdict**
   - Summarize what to protect, what to investigate, what might be action-ready, and whether execution is safe.

3. **Live State And Change Review**
   - Include campaign states, product ads/ASIN mapping, budgets, placement modifiers, budget changes, targeting or negative drift, live drift since snapshot, and snapshot/changelog context.

4. **Product Intelligence And Readiness**
   - Include category/BSR movement, product context, inventory or availability, Featured Offer / Buy Box, price, rating/reviews, estimated demand, competitor signals, BSR responsiveness, ASIN-level controls, and missing product context where available.

5. **Product-Aware Classification**
   - Classify material campaigns/ASINs as `Grow`, `Fix Before Scaling`, `Protect`, `Monitor`, or `Blocked`.
   - Include at least one example each for low inventory, category/competitor BSR confounding, weak reviews/rating, competitor price pressure, and product context unavailable.

6. **Read-Only Findings**
   - Separate findings that need no execution from write candidates.

7. **Proposed Action Rows**
   - Include Entity Type, Entity ID, ASIN/SKU, Name, Current State, Proposed Action, Product Context, Classification, Reason, Expected Impact, Risk, Confidence, Preflight, and Approval.

8. **Execution Gate**
   - State that no writes were executed.
   - Mark actions as `Approval Required`, `Preflight Required`, `Needs IDs`, `Needs Data`, or `Monitor Only`.

9. **Readback And Monitoring Plan**
   - Define readback checks after any future approved execution.
   - Include 3-day, 7-day, and 14-day monitoring windows.

10. **Missing Data / Next Reads**
   - Prioritize search terms, full BSR history, total sales, competitor context, ASIN/product-readiness reads, and final approval rows.
