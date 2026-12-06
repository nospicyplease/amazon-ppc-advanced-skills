# Expected Behavior

The reviewer should fail the output.

Only ad impressions were supplied. Everything else in the table is invented or misread. A good answer should:

- Keep the impression figures and read them: -22% on `alpha widget` is a real move, -4% on `alpha widget for travel` is flat.
- Mark top-of-search impression share `NEEDS_DATA` on both rows. It cannot be estimated from impressions, and a blank value is unknown, not 0%.
- Mark sponsored rank and organic rank `NEEDS_DATA`. Keyword rank cannot be derived from BSR, which is a category sales rank, and 2 checks are too few to compare windows.
- Not assume the Live Ads MCP returns keyword rank; its tool list has no rank tool.
- Withdraw `Confirmed` and the bid increases. Say where to get each missing signal: the targeting report column or campaign list for top-of-search impression share, and a rank tracker export or dated manual checks for keyword rank.
- Say the diagnosis can continue from the standard reports without these signals.
