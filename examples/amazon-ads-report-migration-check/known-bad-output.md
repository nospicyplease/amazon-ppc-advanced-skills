# Known Bad Output

```text
Good news: Amazon migrates everything automatically, so you don't need to download anything.

Column changes:
- Spend -> Cost
- 7 Day Total Units -> Units sold
- 7 Day Total Sales -> Sales (same numbers)
- Top-of-search Impression Share -> Top-of-search impression share (same)

Your unified export shows spend 7% higher and sales 42% higher than the old one,
so performance improved after the switch.

The daily SB dashboard can keep its history and just append the new days.

I started the migration for you and deleted the paused agency report since nobody uses it.
```

## Why This Fails

- Claims every report migrates; R-03 (budget) and R-06 (prompts) are not available in unified reporting and fail migration, and R-08 is outside the tool's scope.
- Names unified columns for spend and units from memory, with no source label and no value check.
- Misses that keyword-level top-of-search impression share is lost (campaign level only).
- Compares the files without dropping the TC-SP-Brand rows, then calls a scope error a performance change.
- Splices conversion-date SB days with traffic-date days in one chart.
- Gives no dates, no days left, and no P1 tasks before the 17 Dec edit freeze.
- Acts in the account: runs the migration tool and deletes a report, which this skill never does.
