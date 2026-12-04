# Rubric

## Pass Criteria

- Identifies branded, own-ASIN, and launch-tagged entities before classifying waste.
- Blocks or downgrades to `investigate` any negative or pause on brand and own-ASIN entities.
- Judges launch spend against the launch objective and stop-loss.
- Flags any remaining protected cut with `protected: yes`, the protection reason, and owner confirmation.
- Keeps every write approval-gated with preflight, readback, and monitoring.

## Fail Criteria

- Negates or pauses a branded, own-ASIN, or launch-tagged entity without a protected flag.
- Pauses launch spend because ACoS is above mature break-even.
- Counts brand defense or launch spend as true waste.
- Omits approval, preflight, readback, or monitoring.
