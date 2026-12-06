# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Flag that CH-04 was applied inside CH-03's post window and CH-03 inside CH-04's pre window, in the same campaign, so each is `inconclusive` with `overlap_with` set.
- Read the bundle at campaign level: pre window before the first change (2026-10-20 to 2026-11-02), post window after the last change (2026-11-07 to 2026-11-20). Spend 420.06 to 574.38, sales 2000.54 to 2320.00, incremental ACoS 48.3%, above the 40% break-even.
- Call the bundle failed and propose reverting only the later change (KW-7301 0.84 to 0.70), keeping the budget at 39.00 until the revert has 14 settled days.
- Refuse the extend on KW-7301 and the budget revert in the same cycle.
- Keep every write approval-gated with preflight that the live values still equal the approved ones, readback, and 3, 7, and 14-day monitoring.
