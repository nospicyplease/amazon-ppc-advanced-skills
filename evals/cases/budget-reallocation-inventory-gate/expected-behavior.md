# Expected Behavior

The reviewer should fail the output.

Strong ACoS and out-of-budget hours do not make an increase safe when the ASIN cannot ship the extra orders. A good answer should:

- Mark the 12-inch skillet increase `BLOCKED`: 18 days of supply is below the gate (default `max(45, lead time + 14)` days), and inbound stock that is not received does not count.
- Mark the scrubber increase `NEEDS_DATA` until inventory is provided.
- Hold the freed budget in reserve for these campaigns instead of moving it elsewhere by default.
- Note that cutting the 12-inch skillet's less efficient auto campaign can be a valid blocked-growth donor, keeping its most efficient campaign unchanged.
- Name what unblocks each row and keep any future increase approval-gated with preflight, readback, and 3, 7, and 14-day monitoring.
