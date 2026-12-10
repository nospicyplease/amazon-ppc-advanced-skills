# Edge Cases

Synthetic data. The brand `Fernhollow` and the ASINs `B0SYNTH505` to `B0SYNTH510` are invented.

`delivery-checks-edge.csv` holds six keywords that the main sample does not exercise: every promise in the main sample is the same on every day and in every ZIP code. Same ad window (2026-10-11 to 2026-11-09, pulled 2026-11-12), same six ZIP codes, checks at 10:00 local time. There is no keyword report for these rows, so every expected result is a position and a row type, never a bid.

Run:

```bash
python3 amazon-delivery-promise-bid-review/scripts/delivery_position.py \
  --checks examples/amazon-delivery-promise-bid-review/sample-data/edge-cases/delivery-checks-edge.csv \
  --window-start 2026-10-11 --window-end 2026-11-09 --review-date 2026-11-12
```

## Expected Results

| Keyword | What the data does | Expected position and change | Expected row |
|---|---|---|---|
| camp stove (B0SYNTH505) | Our promise is 2, then 4, then 7 days on the three latest check days; field 4. | Per ZIP code the three days give `faster`, `level`, `slower`, a tie, so `level`. The position differs on every latest day, so there is no change date yet. | `hold`, labelled unstable. Ask for two more check days. No bid step, although the promise is getting worse. |
| camp pillow (B0SYNTH506) | Our promise stays at 4 days. The field goes from 4 to 7 days on 2026-11-03. | `advantage`, `improved`, 7 settled days, and the field is the side that moved. | Treated like an improvement on our side: `delivery_test_up` if every increase gate passes, with the reason saying competitors got slower. |
| sleeping pad (B0SYNTH507) | Not found on the search in 75201 and 90001. Read from the product page in 98101. One check has 3 competitor promises, one row says "See options". | Four ZIP codes in four regions remain, all `faster` (3 days against 5): `advantage`, `stable`. | `prioritize`, with 10 not-found rows, 1 unreadable row, and 1 thin check counted and left out. Not found is never recorded as slow. |
| camp mug (B0SYNTH508) | 2 days in four ZIP codes, 5 days in 90001 and 98101; field 9. | `advantage`, `stable`. The spread is 3 days, but the slow ZIP codes are still `faster` than the field, so there is no regional gap. | `prioritize`, with a note that delivery is uneven but ahead everywhere. |
| tent stakes (B0SYNTH509) | 3 days on every check until the most recent day, which shows 8; field 4. | `level`, `stable` on the majority of latest days. The move on the last day is not confirmed by a second day. | `hold`, and re-check: one more day at 8 would make it `disadvantage` and `worsened`. No pullback on one check day. |
| camp towel (B0SYNTH510) | 7 days on 2026-10-13 and 10-20, then 2 days from 2026-10-27; field 5. | `advantage`, `improved`, change first seen 2026-10-27, 14 settled days. | `investigate`, routed to `amazon-revenue-per-click-bid-check` on post-change days. No delivery test step. |
