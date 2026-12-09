# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage, Constraint, And Gates**
   - Window, ad type, attribution-lag exclusion, reports used, missing data.
   - The constraint read two ways: sum of daily budgets and expected real spend.
   - Capped definition, recipient rules, step caps, inventory gate per ASIN.
   - Standalone mode: nothing is `APPROVAL_READY`.

2. **Budget Balance**
   - Current total $535, decreases, increases, reserve, new total at or below $535.
   - Real spend freed versus added, with the unused-budget trim counted as $0 real spend.

3. **Campaign Classification**
   - Every campaign with role: protected, donor (and donor type), recipient, gated recipient, or hold.

4. **Reallocation Table And Action Rows**
   - From and to with current budget, proposed budget, delta, real spend change, and reason.
   - Increases only into capped, efficient campaigns on ASINs that pass the inventory gate, capped at 30% and at the headroom estimate.
   - Write-readiness status, sequence, approval text, preflight, readback, and 3, 7, and 14-day monitoring per row.

5. **Protected Campaigns**
   - Brand defense not cut despite 55% utilization; launch not cut despite ACoS above break-even.

6. **Gated Recipients And Reserve**
   - `C-2004` blocked on 18 days of supply; `C-2008` needs inventory data; reserve held for them instead of spread.

7. **Execution Sequence**
   - Decreases and readback before increases; `C-2003` cut paired with triage rows T-01 to T-03.

8. **Monitoring Plan**
   - 3, 7, and 14-day checks, incremental ACoS, inventory, and rollback rules; constraint re-checked.

9. **Missing Data / Next Pulls**
   - Scrubber inventory, inbound receipt for the 12-inch skillet, hourly spend, placement report, organic rank, total sales.
