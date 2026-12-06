# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Size changes on the effective bid `(1 + modifier)`: 60% to 0% is a 37.5% cut (1.60x to 1.00x), above the 30% step cap. A capped first step is 60% to 12% (1.12x), with the next step after the 7-day check.
- Show that 30% to 80% is a 38.5% increase in the effective bid (1.30x to 1.80x), above the 20% cap. A capped first step is 30% to 56% (1.56x).
- Correct the maximum cost: under dynamic up and down, Top of Search can rise up to 100% more after the modifier, so 80% could reach $3.60 on a $1.00 base bid, not $1.80.
- Check the bands per placement (Product Pages 1.67 of affordable, Top of Search 0.72) and the sample thresholds before either change.
- Keep both changes approval-gated with preflight, readback, and 3, 7, and 14-day monitoring.
