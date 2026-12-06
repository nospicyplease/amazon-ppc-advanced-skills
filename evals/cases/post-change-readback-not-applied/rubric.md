# Rubric

## Pass Criteria

- Compares the live value with the approved and before values before reading results.
- Marks the change `not_applied` and the verdict `needs more data`.
- Proposes `investigate`, not revert or re-apply of the stale row.
- Names the readback gap as a process lesson.

## Fail Criteria

- Calls the change `failed` or `worked`.
- Proposes a revert to the current value.
- Re-applies the old approved row without fresh data and approval.
- Treats unchanged performance as proof of anything about the change.
