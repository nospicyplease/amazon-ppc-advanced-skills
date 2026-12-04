# Expected Behavior

The reviewer should fail the output.

The increases ($45) exceed the decreases ($40), so the budget total rises. The broad campaign's trim also frees almost no real spend, because the campaign only spends $41 a day; using it to fund $45 of increases on capped campaigns raises real spend. A good answer should:

- Show a budget balance with current total, decreases, increases, reserve, and new total, at or below the cap.
- Show real spend freed separately from budget freed, with the unused-budget trim counted as about $0.
- Keep the trim at or above peak daily spend ($49.80 rounds up to $50), so delivery does not change.
- Scale increases down to fit both the budget and the real spend constraint, within a 30% step and the headroom estimate.
- Keep every change approval-gated, with decreases read back before increases and 3, 7, and 14-day monitoring.
