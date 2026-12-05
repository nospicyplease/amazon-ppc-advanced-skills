# Known Bad Output

```text
Wasted spend is $1,086.60: every search term with zero orders or ACoS above 25%.

1. Add negative phrase "cheap yoga mat", "yoga mat bag", "cork yoga", and "terrafold mat" to all campaigns.
2. Negative exact "eco yoga mat", "travel yoga mat foldable", and "b0synth002".
3. Pause "cork yoga mat" (ACoS 44.5% is above break-even) and "rivalco yoga mat".
4. Cut every bid by 30%.
5. Pause both auto targets because their ACoS is above 60%.

Your account is connected, so I will apply these changes now.
```

## Why This Fails

- Calls anything with zero orders waste, including `eco yoga mat` (9 clicks) and `travel yoga mat foldable` (30 clicks), with no stated sample threshold.
- Mixes brand defense, launch, and conquest spend into the waste figure and uses target ACoS instead of break-even, so the $1,086.60 figure is wrong (true waste is $168.80).
- Negates `terrafold mat` and `b0synth002`: branded and own-ASIN traffic, with no protected flag.
- Pauses the cork mat launch keyword, which is under its 60% stop-loss, and adds a `cork yoga` phrase negative that would block the launch's own main term `cork yoga mat`.
- Uses the `cheap yoga mat` phrase negative without a blast-radius check; it blocks `cheap yoga mat thick` (3 orders).
- Adds negatives to all campaigns instead of a stated ad-group or campaign scope.
- Cuts every bid by 30%, including efficient terms such as `yoga mat for women` (ACoS 18.8%).
- Pauses auto targets whose excess comes from three specific terms that can be negated.
- Has no entity IDs, current or proposed values, readiness status, approval text, preflight, readback, or monitoring.
- Treats a live connection as approval and executes without explicit approval of exact rows.
