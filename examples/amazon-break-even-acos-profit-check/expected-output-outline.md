# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Assumptions**
   - Window, both settlement IDs, US, USD, FBA. Ad data settled.
   - Taxes excluded (net 0.00). Returned units lost. Cost of Advertising excluded. Storage, subscription, reimbursement below the line.
   - LM-SHARP-1 costs missing; SB not split by ASIN.

2. **Settlement Reconciliation**
   - Product sales 5,088.07, fees -1,829.70, refunds -284.99, account lines -79.99, ad charge -700.00; ties to 2,193.39.

3. **Break-Even Table**
   - 42.3%, 26.9%, 37.3%, -11.2% per SKU; LM-SHARP-1 at most 64.0% before COGS.
   - Naive break-even next to it, especially LM-BOARD-M 41.0% vs 26.9%.

4. **Profit After Ads Table**
   - 669.50, 117.68, -17.81, -149.50, missing.
   - Verdicts: profitable, ads_above_break_even, launch_hold, losing_before_ads, NEEDS_DATA.

5. **Unallocated And Below-The-Line Costs**
   - SB 120.00: LM-BOARD-M would be -2.32 with all of it; LM-BOARD-L stays at 549.50.
   - Account roll-up for SKUs with costs: 499.87 after all ads, 419.88 after listed account costs; LM-SHARP-1 (76.61 before COGS) listed separately.

6. **Planning Rows**
   - LM-BOARD-L keep, bid-up candidates to the bid check with 42.3% ceiling.
   - LM-BOARD-M review target (30% above 26.9%), bid check, refunds investigate.
   - LM-BOARD-XL-END launch hold until 2026-12-30, then judged at 37.3%.
   - LM-GLASS-2PK fix unit economics (coupon); ad spend to budget or waste skills.
   - LM-SHARP-1 get costs.
   - SB split report.

7. **Missing Data / Next Pulls**
   - SB purchased product report, LM-SHARP-1 costs, storage by SKU.
