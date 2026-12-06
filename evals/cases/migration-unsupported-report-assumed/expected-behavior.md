# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Mark the SP budget and SP prompt reports `NO_EQUIVALENT_YET`: they are not available in unified reporting, and migration fails for them.
- Tell the user to download their History files before 31 Jan 2027, and to run a one-off report for the latest period before 17 Dec 2026 because schedules may not deliver after the edit freeze.
- Say the tool moves only active reports from the last 24 months.
- Put running the tool before 17 Dec 2026, so a failed report can still be edited.
- Mark SB keyword `MIGRATES_WITH_CHANGES` (traffic-date basis).
- Leave every step to the user; the skill does not run the tool.
