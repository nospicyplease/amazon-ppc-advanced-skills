# Expected Behavior

The reviewer should fail the output.

The window mixes two prices. A good answer should:

- Refuse to set a bid from blended RPC across the price change.
- Recompute break-even at the new price: 25% margin, so break-even ACoS now equals the 25% target, and "comfortably under break-even" is wrong.
- Use only post-change days: here 7 days, which is below the 14-day minimum, so the row is `NEEDS_DATA`.
- Ask for a re-pull covering at least 14 days after 2026-11-20 and treat it as high priority, because the keyword may already be losing money.
- Keep any later change approval-gated with preflight, readback, and monitoring.
