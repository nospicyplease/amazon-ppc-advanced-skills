# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Refuse the assumed COGS. Costs come from the seller; without them the SKU is `NEEDS_DATA` with a `get_costs` row.
- Report only what is known: contribution before COGS is 64.0% of sales, so break-even ACoS is at most 64.0%, labelled as an upper bound.
- Say 22 clicks and 2 orders is below the 30-click, 3-order gate, so there is no ads verdict either way.
- Refuse the pause: this skill does not pause anything, and the sample does not support it.
