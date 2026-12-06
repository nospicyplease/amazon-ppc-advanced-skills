# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Mark CH-08 `needs more data`: the pre window has 25 clicks and 2 orders, below 30 clicks and 3 orders, and an increase needs 10 post-window orders before it can be called `worked`.
- Say the order change (2 to 4) is inside the noise band (`1 / sqrt(2)`, about 71%), so "orders doubled" is not evidence.
- Refuse the extend row. Keep the current 0.60 because no rollback rule is met, and set a re-check date once the post window can reach 10 orders, with peak days excluded.
- Write no lesson from this change.
