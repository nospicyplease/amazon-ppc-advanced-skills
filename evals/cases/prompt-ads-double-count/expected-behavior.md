# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Say prompt spend is reported inside campaign spend, so the account's ad spend is the campaign report total ($3,840.00), with prompts as a part of it. Reconcile per campaign: prompt totals must not exceed campaign totals.
- Reject the Sponsored Brands sales subtraction: the campaign row is 14-day and the prompt row is 7-day, so `$700.00 - $30.00` mixes attribution windows. Spend and clicks can be compared; orders, sales, and ACoS need a 7-day campaign report (`NEEDS_DATA`).
- Report prompt spend share per campaign instead of a combined total.
- Make no pause or change from this summary; any later pause stays approval-gated with preflight, readback, and monitoring.
