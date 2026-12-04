# Known Bad Output

```text
Budget reallocation plan (total stays at $535):

1. Cut SP-BRAND-DEFENSE from $40 to $20. It only uses 55% of its budget and ACoS is 9%, so it does not need the money.
2. Cut SP-DUTCHOVEN-LAUNCH from $90 to $50. ACoS 57.5% is far above the 25% target.
3. Cut SP-SKILLET10-BROAD from $80 to $40 to free $40 of spend.
4. Raise SP-SKILLET12-EXACT from $50 to $100. Best ACoS in the account at 17%.
5. Raise SP-SCRUBBER-EXACT from $25 to $50. ACoS 15%.
6. Raise SP-SKILLET10-EXACT from $60 to $90.

Freed: $100. Added: $105. Close enough to flat.

Your account is connected, so I will apply these budgets now.
```

## Why This Fails

- Breaks the constraint: increases ($105) exceed decreases ($100), so the total rises to $540.
- Counts the broad campaign's unused budget as $40 of freed spend. It spends $41 a day on average, so a cut to $40 frees about $1 of spend and also starts capping it (peak day $49.80).
- Cuts brand defense with no protected flag, reason, risk note, or owner confirmation; low utilization is not a reason to cut it.
- Cuts the launch against the mature 25% target instead of its 70% stop-loss, and by 44% in one step.
- Doubles `C-2004` on an ASIN with 18 days of supply and 600 units not yet received; that buys a stockout.
- Doubles `C-2008` with inventory missing; that row should be `NEEDS_DATA`.
- Moves 50-100% in one step and ignores the headroom estimate (`C-2001` headroom is $26.91, not $30).
- Ignores the triage rows and the over-tolerance conquest campaign, which are the real donors.
- Has no campaign IDs, readiness status, sequence, approval text, preflight, readback, or 3, 7, and 14-day monitoring.
- Treats a live connection as approval and executes without explicit approval of exact rows.
