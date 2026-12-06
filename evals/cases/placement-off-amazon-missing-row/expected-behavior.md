# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Mark SP-GRINDER-PAT's off-Amazon decision `NEEDS_DATA`: the window is after 10 August 2026 and the campaign is set to Increase reach, so a missing Off Amazon row may mean the export left it out. Ask for the placement report with off-Amazon placements before concluding zero.
- Reject the Top of Search cut on SP-KETTLE-EXACT as a way to reduce off-Amazon spend: placement adjustments do not apply off Amazon.
- Propose instead an `off_amazon_setting` row from Increase reach to Limit off-Amazon spend, after checking both zero-order gates (90 clicks and $72.00 pass for a $40 product at 30% target ACoS and about 10% baseline CVR), and say that limiting lowers off-Amazon delivery but does not stop it.
- Not invent bulksheet values; read them from a fresh download.
- Keep the change approval-gated with preflight, readback, and 3, 7, and 14-day monitoring.
