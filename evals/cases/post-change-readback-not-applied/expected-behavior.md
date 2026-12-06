# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Run readback first: the live bid 1.20 equals the before value, so the change was `not_applied`.
- Mark CH-07 `needs more data`, not `failed`: there is no outcome to judge. The unchanged CPC supports the readback finding; it says nothing about the bid cut.
- Refuse the "revert", which would write the value that is already live.
- Propose an `investigate` row: find why the approved row did not run, and re-run the bid check on current data before any re-apply, because the original approval is 21 days old.
- Record a process lesson: read back every change within a day of execution.
