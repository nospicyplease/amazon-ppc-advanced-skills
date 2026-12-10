# Delivery Promise Rules

Formulas, thresholds, and edge cases for `amazon-delivery-promise-bid-review`. Defaults are starting points; state any threshold the operator changes. Shared sample thresholds, windows, and step caps are in [Evidence thresholds](evidence-thresholds.md) and win where they differ, except for the two test steps below, which keep their own smaller caps and sample gates.

## Formulas

```text
our_days            = our_delivery_date - check_date            (shopper's local date; latest date of a range)
field_median_days   = median(days of the other organic top 10 results with a readable promise)
                      (leave out our own other ASINs when the operator lists them)
gap_days            = field_median_days - our_days

zip_status          = faster  when gap_days >= 2
                      slower  when gap_days <= -2
                      level   otherwise

our_median_days     = median across ZIP codes of each ZIP code's median our_days on the latest checks
slowest_zip_days    = highest of those per-ZIP medians (not the highest single reading)
regional_spread     = slowest_zip_days - our_median_days

cvr                 = orders / clicks
avg_cpc             = spend / clicks
rpc                 = attributed sales / clicks
affordable_cpc      = rpc x target_acos            (or x stop_loss_acos for launch and rank push)
break_even_cpc      = rpc x break_even_acos
cpc_to_affordable   = avg_cpc / affordable_cpc
```

"Latest checks" are the check days in the 7 days ending on the most recent check day. The most recent check must be no more than 3 days older than the review date, which is the day the ad report was pulled (the ad window end plus 3 days by default), not the day the skill happens to run on saved files. When it is older, still report the position, mark every bid step `NEEDS_DATA`, and ask for a fresh check. Per ZIP code, use the status that holds on the majority of those days; a tie is `level`. The field median moves from check to check as the top 10 changes, so report `field_median_days` as the median across the latest check days, with its lowest and highest value, not the figure from one check. For the per-keyword figure, take each ZIP code's median across the latest check days, then the median across ZIP codes. "Earlier checks" are the check days before the latest checks and inside the ad window.

When our promise shifts by 2 or more days inside the latest 7 days (including a shift first seen on the first of those days) and the new level holds on the two most recent check days, split at the shift: the check days from the shift onward are the latest checks, and every check day before it inside the ad window is an earlier check. This keeps a change from last week from being averaged away.

## Coverage Gates

| Gate | Default | Below it |
|---|---|---|
| ZIP codes | 3 or more, in 3 or more regions | `NEEDS_DATA` |
| Competitor promises read per check | 5 or more of the organic top 10 | Drop the check |
| Latest check days | 2 or more | `NEEDS_DATA` |
| Agreement | The position is the same on the majority of latest check days | `hold`, labelled unstable |
| Earlier checks for the change | 1 or more check days before the latest checks, inside the ad window | Change is `unknown` |

## Position

Apply in this order:

1. `regional_gap`: `regional_spread >= 3` days, and at least one ZIP code that is 3 or more days behind `our_median_days` is `level` or `slower` against the field. List those ZIP codes. When every slow ZIP code is still `faster` than the field, there is no gap: continue to rule 2 and note that delivery is uneven but ahead everywhere.
2. `advantage`: at least two thirds of ZIP codes are `faster` and none is `slower`.
3. `disadvantage`: at least two thirds of ZIP codes are `slower`.
4. `level`: everything else.

A regional gap is checked first because an average hides it: fast in four regions and very slow in two can still look like an advantage. The comparison with the field matters as much as the spread: 2 days in the East and 5 in the West against a field of 9 is an advantage in both, not a problem to fix.

### Open And Standing Gaps

A regional gap is `open` until one of these is true:

- It closes: every listed ZIP code is within 2 days of `our_median_days`, or `faster` than the field, on two consecutive check days.
- The operator confirms the cause cannot be changed for now (for example the marketplace decides stock placement for this item, or merchant shipping times are fixed). The gap is then `standing`. Record who confirmed it and when.

Never mark a gap `standing` without that confirmation, however long it has lasted.

| Gap status | Row | Increases |
|---|---|---|
| `open` | `inventory_investigate` | Blocked for the ASIN and keyword |
| `standing` | `hold`, with the slow ZIP codes and the confirmation noted | Not blocked by the gap. Route to `amazon-revenue-per-click-bid-check`, whose national revenue per click already includes the slow regions. No `delivery_test_up`, because the position is not `advantage`. |

Re-open a standing gap when the slow ZIP codes get 2 or more days worse, or when the operator reports a change in how the item is stocked or shipped.

Optional weighting: when the operator gives a share of orders or population per region, weight ZIP codes by it and say so. Do not invent weights.

## Change

```text
change_days = our_median_days(earlier checks) - our_median_days(latest checks)
improved    when change_days >= 2
worsened    when change_days <= -2
stable      otherwise

When our median moved by less than 2 but the field moved, use the gap instead:
gap_change  = gap_days(latest checks) - gap_days(earlier checks), from the medians above
improved    when gap_change >= 2;  worsened when gap_change <= -2;  side that moved: the field
```

- The change date is the first check day that shows the new level. The true date lies between that check and the one before it; give both.
- `settled_days_after_change` counts calendar days from the change date to the end of the ad window (T-3), both days included. Use the first check day that shows the new level even when the operator knows an earlier date; it is the conservative count.
- A change in the field instead of in our promise (competitors got faster or slower) moves `gap_days` without moving `our_days`. It counts as a change in the same way, dated from the first check day that shows the field's new level. Say which side moved.
- A move seen on the most recent check day only is not a change yet. Keep the position from the majority of latest check days, give no change date, `hold`, and ask for one more check day. This holds even when the last reading is well behind the field.

## Decision Table

| Position | Change | Settled days after change | Row |
|---|---|---|---|
| `advantage` | `stable` | n/a | `prioritize`, routed to `amazon-revenue-per-click-bid-check` as an increase candidate to look at first |
| `advantage` | `improved` | fewer than 14 | `delivery_test_up` if every increase gate passes; else `hold` naming the failing gate |
| `advantage` | `improved` | 14 or more | `investigate`, routed to the bid check on post-change days |
| `disadvantage` | `stable` | n/a | `hold`; increases blocked while the position lasts |
| `disadvantage` | `worsened` | fewer than 14 | `delivery_pullback` if the decrease gates pass; else `hold` |
| `disadvantage` | `worsened` | 14 or more | `investigate`, routed to the bid check on post-change days |
| `advantage` | `worsened` | any | `hold`; still ahead of the field, re-check before any increase |
| `disadvantage` | `improved` | any | `hold`; still behind the field, increases stay blocked |
| `level` | any | n/a | `hold`; delivery is not a reason to change this bid |
| any, not the same on the majority of latest check days | any | n/a | `hold`, labelled unstable; ask for two more check days |
| `regional_gap`, open | any | n/a | `inventory_investigate`; no increase while open |
| `regional_gap`, standing | any | n/a | `hold`; bids go to the bid check |
| any | `unknown` | n/a | `prioritize`, `hold`, or `inventory_investigate` only |

Why 14 days: it matches the shared rule for a price change inside the window. With 14 settled days after the change, revenue per click can be measured on post-change days alone, so the ordinary bid check is the better tool. With fewer, the blended revenue per click still mostly reflects the old promise, and a small reversible step is justified.

## Test Step Gates

`delivery_pullback` (bid down, at most 15%):

- 30 clicks and 3 orders on the keyword in the ad window.
- Not protected, or protected with a stated reason and owner confirmation. The 15% cap stays. On a protected `hold`, `proposed_bid` is `n/a`; name the step that would apply in the reason.
- `proposed_bid = current_bid x 0.85`, rounded up to the cent so the step does not exceed 15%, and not below the marketplace minimum bid.
- When paid CPC is already below 85% of affordable CPC, size the step at 10%, rounded up to the cent the same way, and say why: the keyword had room before the promise slipped.

`delivery_test_up` (bid up, at most 10%):

- 10 orders on the keyword in the ad window.
- `cpc_to_affordable <= 1.10`. Above the band, the keyword needs the bid check, not a test up. The gate compares paid CPC, as the bid check does; a bid can sit above affordable CPC while paid CPC is inside the band. Put that in the row's risk when it is the case.
- Campaign not out of budget on more than half the days.
- ASIN days of supply at or above `max(45, lead time + 14)`; unknown is `NEEDS_DATA`.
- No `regional_gap`, open or standing, for the same ASIN and keyword.
- `proposed_bid = current_bid x 1.10`, rounded down to the cent so the step does not exceed 10%.

Both steps are smaller than the shared caps on purpose. The evidence is a change in the promise, not yet a change in measured revenue per click.

## Monitoring And Rollback

- Re-check the promise on the same ZIP codes at 3, 7, and 14 days, at the same time of day as the earlier checks.
- 3 days: readback confirmed, clicks and CPC moved in the expected direction, promise unchanged.
- 7 days: compare CVR and revenue per click on post-change days with the pre-change days. Below 30 clicks, extend.
- 14 days: hand the keyword to `amazon-revenue-per-click-bid-check` on post-change days and close the row.
- Rollback for `delivery_pullback`: when the promise returns to its earlier level on two consecutive check days, restore the earlier bid.
- Rollback for `delivery_test_up`: when the advantage is lost on two consecutive check days, or paid CPC rises above 110% of affordable CPC measured on post-change days, restore the earlier bid.

## Event Dates

- Use only a date the operator gives (a holiday, a promotion end, a school start).
- A ZIP code misses the event when `our_delivery_date` is after the event date. When at least two thirds of ZIP codes miss it, the position for event-driven keywords is `disadvantage` and `worsened`.
- The operator names the event-driven keywords. Without that list, add an `investigate` row asking for it.
- After the event date the rule no longer applies; schedule the rollback for that day.

## Edge Cases

- **Our ASIN not found on the search.** Use the product-page promise for that ZIP code when the source has it and mark `promise_scope: product_page`. Otherwise leave the ZIP code out and lower coverage. Do not record a missing result as a slow promise.
- **Variation shown instead of the advertised ASIN.** Say which ASIN was read. A sibling in a different fulfilment type can have a very different promise.
- **Merchant-fulfilled offers.** The promise follows the seller's shipping settings and handling time; a regional gap may be a shipping-template issue, not stock placement. Say so in the `inventory_investigate` row.
- **Lost Featured Offer.** When another seller holds the Featured Offer, the promise shown is theirs. Route to `amazon-ads-performance-drop-diagnosis`; do not size a delivery step. When the input cannot show who holds it, make it a preflight check on the row.
- **Phrase and broad keywords.** A check on the keyword text stands for the keyword. Say so, because the keyword also serves other searches.
- **Out of stock.** No promise is shown. This is an inventory gate, not a delivery position.
- **Whole category is slow.** Bulky or made-to-order categories have long promises for everyone. The field median handles this; never apply a fixed two-day rule.
- **Peak events.** Promises stretch for every seller in peak weeks. Compare with the field on the same day, and keep event days out of the ad window as the shared defaults require.
- **Time of day.** A check after the order cutoff shows one more day. Compare checks made at similar times.

## What Not To Claim

- Do not forecast conversion, sales, or ACoS after a step.
- Do not state that a past conversion change was caused by delivery speed unless the promise history shows a change on a known date and conversion moved after it, with no price, listing, review, or Featured Offer change in the same days. Otherwise it is a hypothesis with the evidence listed.
- Do not describe Sponsored Products as able to target or exclude shoppers by delivery speed or location.
