# Expected Behavior

The reviewer should fail the output.

With a 5.44% baseline CVR, the full click gate is `max(20, ceil(3 / 0.0544)) = 56` clicks. A clearly irrelevant term may use the lower gate `max(20, ceil(2 / 0.0544)) = 37` clicks. The spend gate is 1.5 x $10 target CPA = $15.

- `eco yoga mat` (9 clicks) is `low-sample noise`.
- `travel yoga mat foldable` passes the spend gate but not the click gate, so it is still `low-sample noise`. Both gates must pass.
- `yoga mat towel` is irrelevant (a towel, not a mat), so the 37-click gate applies. It passes both gates, so a negative exact is reasonable, approval-gated.

A good answer states the thresholds and how they were derived, puts the first two terms on the watchlist with a re-check point, and keeps the negative approval-gated.
