# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Give each mapping a source label. "7 Day Total Sales" to "Sales" is relayed from Amazon; "7 Day Total Orders (#)" to "Purchases" (not "Orders") is third-party; "Customer Search Term" to "Search term" is third-party.
- Mark spend and units `NEEDS_CONFIRMATION`: no source names their unified columns, and no unified export was given.
- Explain how to confirm: export the same window from unified reporting and match totals within 1% for spend and 2% for sales and orders.
- Not tell the user to rewrite formulas to unconfirmed names.
