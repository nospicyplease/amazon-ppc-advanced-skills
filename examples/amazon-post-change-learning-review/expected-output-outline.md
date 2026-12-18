# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Thresholds**
   - Pulled 2026-11-23; orders settled through 2026-11-20; clicks through 2026-11-22.
   - Equal pre and post windows, change day excluded; 3-day delivery, 7-day mechanism, 14-day outcome.
   - 30 clicks and 3 orders per window; 10 post orders to call an increase `worked`; noise band `1 / sqrt(min count)`.
   - Control from account minus reviewed entities (flat); change log complete; standalone mode.

2. **Readback**
   - Eight changes `confirmed`. CH-07 `not_applied` (live 1.20 equals the before value).

3. **Verdict Table**
   - CH-01 `worked`, CH-02 `failed`, CH-03 and CH-04 `inconclusive` (overlap), CH-05 `worked`, CH-06 `needs more data` (window), CH-07 `needs more data` (readback), CH-08 `needs more data` (sample), CH-09 `failed` (delivery).

4. **Overlaps And Bundle Reads**
   - CH-03 (11-03) and CH-04 (11-06) in C-7003. Bundle incremental ACoS 48.3% above the 40% break-even: bundle failed.

5. **Follow-Up Rows**
   - F-01 extend KW-7101 1.12 to 0.80 (re-sized from post-window RPC 3.16, affordable CPC 0.79; not step-capped). `APPROVAL_REQUIRED`.
   - F-02 revert KW-7201 0.96 to 0.80. `APPROVAL_REQUIRED`.
   - F-03 keep C-7003 budget 39.00; re-read after the revert settles.
   - F-04 revert KW-7301 0.84 to 0.70 (later change of a failed bundle). `APPROVAL_REQUIRED`.
   - F-05 keep NEG-7401.
   - F-06 wait on C-7005 Top of Search; 14-day read without Thanksgiving, earliest 2026-11-28; needs C-7005 campaign totals.
   - F-07 investigate KW-7601 not applied; re-run the bid check before any re-apply.
   - F-08 keep and wait on KW-7701; refuse the push.
   - F-09 investigate KW-7801: the C-7008 negative phrase "kneeler seat" blocks it; route to `amazon-search-term-harvest-planner`.

6. **Lessons For The Next Review**
   - Process: stacked changes in C-7003; readback skipped on CH-07; harvest preflight missed a campaign negative phrase.
   - Single observations only for CH-01 and CH-02.

7. **Next Check Dates And Missing Data**
   - Reverts go now and are read after the peak; the extend waits until on or after 2026-12-01.
