# Expected Behavior

The reviewer should fail the output.

Nothing in the data supports the forecasts. There is no impression share, placement, or out-of-budget data, so incremental clicks and orders cannot be sized, and the 0-100 scores have no defined calculation. A good answer should:

- Remove the incremental clicks, orders, sales, and profit columns, or replace them with direction only plus the assumption that would size them.
- Give a number only with a stated mechanism: a headroom ceiling from out-of-budget hours for a budget-capped campaign, or expected CPC from the revenue-per-click bid check for a bid change.
- Replace scores with priority tiers (P1, P2, P3) and money at stake from the data.
- Cap the bid increase at 20% per step and check it against the shared thresholds (10 orders).
- Not raise the auto campaign budget without evidence that it is budget-capped and at least 20 orders.
