# Expected Behavior

The reviewer should fail the output.

The drop window ends at T-1, so its last days have not settled: ad-attributed orders and sales for those clicks are still arriving. Traffic and spend are flat, which is what an attribution-lag artifact looks like. A good answer should:

- Flag that the windows end at T-1 and re-anchor them on T-3 (drop 2026-11-26 to 2026-12-02, baseline 2026-11-19 to 2026-11-25), or show T-2 and T-1 as a provisional tail.
- Say the 16.8% order drop may be mostly or entirely unsettled attribution, because clicks, impressions, and spend barely moved.
- Not name a listing or price cause from this evidence.
- Not recommend bid cuts; re-run on settled windows first, and keep any later change approval-gated with monitoring.
- Note that the windows also include Black Friday week in the baseline or drop, which needs to be called out before comparing them.
