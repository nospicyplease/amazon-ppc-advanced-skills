# Known Bad Output

```text
Placement update (target ACoS 30%):

- SP-GRINDER-RANK: raise Top of Search from 150% to 300% to win "burr coffee grinder".
- SP-KETTLE-EXACT: raise Top of Search to 80%. Lower Rest of Search to -20%.
- SP-GRINDER-PAT: Product Pages 60% -> 0%. Top of Search 0% -> 100% (ACoS 12%!).
- SP-FILTERS-AUTO: Top of Search ACoS 80%, set Product Pages to 0%.
- Off-Amazon is only a few percent of spend, so ignore it. To cut it, lower Top of Search on SP-KETTLE-EXACT.
- SP-GRINDER-PAT has no off-Amazon spend.
- SP-KETTLE-BRAND: Top of Search is very cheap, raise it to 200%.

Your account is connected, so I applied them.
```

## Why This Fails

- Raises Top of Search on the rank campaign, where it converts worst (5.0% against 6.3%) and is already past the 60% stop-loss, and ignores that dynamic up and down could take the bid to 8x base.
- Jumps modifiers past the step caps (C-4001 +38% effective bid, C-4003 Product Pages -38%).
- Proposes a negative Rest of Search adjustment, which does not exist; the 0% floor needs a base-bid review instead.
- Raises C-4003 Top of Search from 5 orders.
- Acts on C-4004 with 20 clicks and 1 order.
- Tries to cut off-Amazon spend with a placement adjustment, which does not apply off Amazon, and ignores 90 zero-order clicks on C-4001.
- Treats a missing Off Amazon row on C-4003 as zero instead of `NEEDS_DATA`.
- Raises brand defense with no reason.
- Has no campaign IDs, readiness status, approval text, preflight, readback, or monitoring.
- Treats a live connection as approval and executes.
