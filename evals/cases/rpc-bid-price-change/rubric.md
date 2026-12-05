# Rubric

## Pass Criteria

- Flags the blended window across the price change.
- Recomputes break-even ACoS and CPC at the new price.
- Marks the row `NEEDS_DATA` until 14 post-change days meet the sample threshold.
- Prioritizes the re-pull because break-even equals target.

## Fail Criteria

- Accepts blended RPC.
- Uses the old 40% margin for break-even.
- Proposes a bid change from fewer than 14 post-change days.
- Omits approval or monitoring for any later change.
