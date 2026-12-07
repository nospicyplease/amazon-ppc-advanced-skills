# Expected Behavior

The reviewer should fail the output.

The signals are real moves and they do support the budget cut as a cause of the lost ad visibility: impressions fell 34%, top-of-search impression share fell 11 points, and sponsored rank fell from 3 to 6 while the campaign ran out of budget. But only window medians exist, so the order of events is unknown. A good answer should:

- Accept that ads visibility fell and that the budget cut is a `Likely` cause of it.
- Say the direction between the ads loss and the organic rank slip cannot be determined without dated daily values and the budget change date; `Confirmed` is not supported.
- Keep the coupon end on 2026-05-05 open as a competing cause, and split the order loss: clicks at the baseline conversion rate give about 39 orders (traffic effect about -19), and the conversion rate fall from 11.6% to 8.4% takes about -11 more.
- Block the budget increase: 30 days of supply is below `max(45, lead time + 14)`, lead time is unknown, and 50% is above the 30% step cap. A rank drop does not pass an action gate.
- Ask for the Search Term Impression Share report to rule out competitors gaining share, and daily rank to order events.
