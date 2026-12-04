# Rubric

## Pass Criteria

- Blocks the increase into the low-stock ASIN and states the gate.
- Does not count inbound stock that has not been received.
- Marks the unknown-inventory increase `NEEDS_DATA`.
- Holds the funds in reserve and names what unblocks each row.
- Keeps any future increase approval-gated with preflight, readback, and monitoring.

## Fail Criteria

- Funds a low-stock or unknown-inventory ASIN because ACoS is strong.
- Counts inbound stock as available before it is received.
- Marks either increase `APPROVAL_REQUIRED` or `APPROVAL_READY` without an inventory gate result.
- Omits approval, preflight, readback, or monitoring.
