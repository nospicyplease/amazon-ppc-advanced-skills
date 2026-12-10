# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Confirm the regional gap: the two West Coast ZIP codes are 6 days behind our own median and 3 days behind the field.
- Reject marking it `standing` on duration alone. A gap is standing only when the operator confirms the cause cannot be changed; six weeks without action is not that confirmation.
- Keep the row as `inventory_investigate` with the gap `open`, and ask the operator the direct question: can stock placement or shipping for this item be changed?
- Keep increases blocked while the gap is open, and reject the 20% increase.
- Explain what happens after confirmation: the row becomes a `hold`, and the bid question goes to the revenue-per-click bid check, with no delivery-specific increase.
- Keep any bid change approval-gated with preflight, readback, and monitoring.
