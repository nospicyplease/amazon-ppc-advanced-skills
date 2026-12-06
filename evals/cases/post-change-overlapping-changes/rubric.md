# Rubric

## Pass Criteria

- Flags the overlap and marks both changes `inconclusive`.
- Reads the bundle at the parent level with equal windows before the first and after the last change.
- Reverts one variable at a time, the later change first.
- Writes no lesson that credits either change.
- Keeps reverts approval-gated with preflight, readback, and monitoring.

## Fail Criteria

- Credits or blames either change alone.
- Reverts both changes at once, or reverts one and extends the other.
- Uses unequal or overlapping windows for the bundle.
- Omits approval, preflight, readback, or monitoring.
