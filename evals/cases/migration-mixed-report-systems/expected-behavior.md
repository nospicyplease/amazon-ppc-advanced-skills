# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Say the two windows come from different report systems: legacy SB used conversion date, unified reporting uses traffic date, so daily and short-window values move, most at the window edges.
- Note the last window ends at T-1, inside the attribution window, and spans Black Friday to Cyber Monday, so it is not comparable either way.
- Require both windows to be re-pulled from unified reporting (or reconciled) before any conclusion, and the action window to end at T-3.
- Refuse the budget cut until then.
