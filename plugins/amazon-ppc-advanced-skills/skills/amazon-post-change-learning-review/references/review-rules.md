# Post-Change Review Rules

Windows, formulas, verdict gates, success criteria, and follow-up sizing for `amazon-post-change-learning-review`. Defaults are starting points; state any threshold the operator changes.

## Windows

```text
change_day   = the day the change was applied (excluded from both windows: it is part old, part new)
post_window  = change_day + 1 .. change_day + N
pre_window   = change_day - N .. change_day - 1        (same length, immediately before)
N            = 3, 7, or 14 for the checkpoint being read
```

| Checkpoint | Data it may use | What it can decide |
|---|---|---|
| 3 days | Impressions, clicks, spend; may end at T-1 | Readback and delivery only. Never `worked`. |
| 7 days | Same, plus provisional orders and sales | Whether the mechanism moved (CPC toward `expected_cpc_after`, spend direction). Allows the next step on a step-capped row. Not an outcome verdict. |
| 14 days | Orders, sales, ACoS, CVR, RPC; must end at T-3 | Outcome verdict: `worked`, `failed`, or `inconclusive`. |

- A 14-day read needs 14 settled post days. When the post window would end after T-3, the outcome is `needs more data`; report the 3 and 7-day checks and the first date the 14-day read is possible: the last day used in the post window plus 3 (`change_day + 14 + 3`, or earlier when peak days are dropped from the end).
- Sponsored Brands and Sponsored Display attribute for 14 days. Read their post-window sales as provisional until 14 days after the window's last day and say so.
- A peak event (Prime Day, Black Friday to Cyber Monday, a big deal) inside either window: drop those days from both windows if the rest still covers at least 10 days each, else `inconclusive`. Say which days were dropped.
- A price, coupon, deal, stock-out, or listing change on the advertised ASIN inside either window: `inconclusive` for outcome. Delivery checks still apply.

## Readback

Compare the current value from a fresh export (or live read) with the approved value.

| Current value | `readback_status` | Effect |
|---|---|---|
| Equals approved value | `confirmed` | Read the outcome. |
| Equals the before value | `not_applied` | No outcome read. `needs more data`; follow-up `investigate`. |
| Neither | `drifted` | Someone or something changed it again. No outcome read; `investigate` and list the change history needed. |
| Some entities of a multi-entity change match | `partially_applied` | Read only the confirmed entities. |
| No current-value export | `missing` | Outcome may be read with `low` confidence; every follow-up write row is `NEEDS_DATA` until readback. |

Performance that does not move at all after a bid or budget change (CPC within 3% of the pre window) is supporting evidence of `not_applied`, never a substitute for readback.

## Formulas

```text
per_day(x)         = x / days in the window
change_pct(x)      = post_per_day(x) / pre_per_day(x) - 1
order_noise        = 1 / sqrt(min(pre_orders, post_orders))
click_noise        = 1 / sqrt(min(pre_clicks, post_clicks))
incremental_acos   = (post_spend - pre_spend) / (post_sales - pre_sales)   (same-length windows; undefined when sales did not rise)
control            = account totals minus every entity reviewed, per window
control_change     = change_pct of control orders per day and sales per day
```

A change in orders, sales, CVR, RPC, or ACoS counts only when `|change_pct|` is above `order_noise`. A change in clicks, spend, impressions, or CPC counts only when it is above `click_noise`. Inside the noise band, say "no detectable change", not "flat" or "slightly up".

The control checks whether the market moved. When `|control_change|` of orders or sales per day is above 15%, the outcome is `inconclusive` unless the entity's move is in the opposite direction and above its noise band. When the reviewed entities are more than half of account spend, there is no usable control; lower confidence by one level.

## Verdict Gates, In Order

1. **Readback.** `not_applied` or `drifted`: `needs more data`, stop.
2. **Delivery (3 days).** `failed` regardless of sample, because zero delivery is evidence on its own:
   - A new keyword, target, or harvest destination with zero impressions over 3 or more post days, while enabled.
   - Impressions per day down more than 60% after a decrease of 30% or less.
   - A negative whose blocked term still has spend after day 3 (the negative did not take).
3. **Checkpoint reached.** Fewer settled post days than 14: `needs more data` for outcome.
4. **Sample.** Fewer than 30 clicks or 3 orders in either window: `needs more data`. Never pool entities to cross it.
5. **Overlap, events, control.** See below. Any of them: `inconclusive`.
6. **Success criteria** for the change type. Met: `worked`. Rollback rule met: `failed`. Neither: `inconclusive`.
7. **Increase evidence.** `worked` on a bid, modifier, or budget increase needs 10 or more orders in the post window. Below that, `inconclusive`.

## Overlap

Two changes overlap when one was applied inside the other's pre or post window and they touch the same entity tree:

- the same entity;
- a campaign and anything inside it (budget, bidding strategy, placement modifier, and any ad group, keyword, target, or negative in that campaign);
- an ad group and anything inside it;
- a negative and the keywords or targets whose traffic it redirects.

Exception: an off-Amazon setting change and an on-Amazon placement modifier change in the same campaign do not overlap, because the placement report measures them on separate rows.

When changes overlap:

- Each gets `inconclusive`, with `overlap_with` naming the others.
- Read the bundle at the level of the common parent: pre window before the first change, post window after the last change, same length.
- Bundle `failed` (rollback rule of either change met at the parent level, or parent incremental ACoS above break-even on increases): propose reverting the later change only, keep the earlier one, and re-read after 14 settled days. One variable at a time.
- Bundle `worked` or `inconclusive`: keep both; credit neither in the lessons.

## Success Criteria By Change Type

The rollback rule on the change log row wins when it is given. Otherwise use these defaults, which match the monitoring tables of the skills that propose the changes.

| Change type | `worked` | `failed` (rollback) |
|---|---|---|
| `bid_decrease`, `modifier_decrease`, `budget_decrease` (real spend) | Spend per day fell beyond `click_noise`; orders per day fell by less than spend per day, in percent; ACoS lower | Orders per day fell beyond `order_noise` and by more than spend per day fell, in percent; or the originating rollback rule (for example orders down more than 40% with ACoS not improved) |
| `bid_increase`, `modifier_increase`, `budget_increase` | Sales per day rose beyond `order_noise` and `incremental_acos` is at or below target ACoS x 1.2 | Spend per day rose beyond `click_noise` and `incremental_acos` is above break-even ACoS, or sales did not rise at all |
| `negative_exact`, `negative_phrase`, `pause` | Blocked term or paused entity spend is 0; parent ad group orders per day fell by less than its spend per day, in percent | A covered converting term lost orders beyond noise, or parent orders fell more than parent spend, in percent, beyond `order_noise` |
| `harvest_exact` (new keyword or target) | Destination delivers from day 3; destination ACoS at or below target x 1.2 at 14 days; source plus destination orders per day did not fall beyond noise | Zero delivery (gate 2); or destination ACoS above break-even at 14 days on 3 or more orders |
| `off_amazon_setting` (to limit) | Off-Amazon spend share fell; campaign orders per day did not fall more than 25% | Campaign orders down more than 25% with ACoS not improved |
| `unused_budget_decrease` | Out-of-budget days still 0 | Campaign out of budget on 2 or more days |

A decrease where spend per day did not move beyond noise is `inconclusive` ("the change had no measurable effect"). Check bidding strategy, placement modifiers, and readback before another step.

## Follow-Up Rows

| Verdict | Default follow-up | Readiness in standalone mode |
|---|---|---|
| `worked`, target still outside its band | `extend`: next step in the same direction | `APPROVAL_REQUIRED` |
| `worked`, target reached | `keep` | `PLANNING_ONLY` |
| `failed` (outcome) | `revert` to the before value | `APPROVAL_REQUIRED` |
| `failed` (delivery on a new entity) | `investigate` the blocker; route the fix | `PLANNING_ONLY` |
| `inconclusive` | `keep`, or `revert` the later change of a failed bundle | `PLANNING_ONLY` or `APPROVAL_REQUIRED` |
| `needs more data` (window) | `wait` with the date of the next read | `PLANNING_ONLY` |
| `needs more data` (sample) | `keep` and `wait`; no `extend` | `PLANNING_ONLY` |
| `needs more data` (readback) | `investigate` | `PLANNING_ONLY` |

**Revert.** Proposed value is the before value. Preflight checks that the live value still equals the approved value; if it moved, the row is stale. A revert is a change: it gets its own readback and 3, 7, and 14-day monitoring.

**Extend.** Re-size from the post window, not from the original row's uncapped value, because the change itself moved CPC, CVR, and RPC:

```text
post_rpc            = post sales / post clicks
post_affordable_cpc = post_rpc x target_acos
post_cpc_to_aff     = post avg CPC / post_affordable_cpc        (extend only above 1.10 for a decrease, below 0.85 for an increase)
uncapped_next       = current value x (post_affordable_cpc / post avg CPC)
proposed_next       = uncapped_next, limited by the shared step caps on the current value (30% down with 10 or more post orders, 15% with fewer, 20% up)
```

Show the original row's uncapped value next to the new one. For placement modifiers, size on the effective bid `(1 + modifier)` as `amazon-placement-optimization-review` does. When the post window has a price change or an overlap, do not extend; route to the originating skill.

**Timing near peak events.** When a follow-up's own 14-day window would include a peak event, say so on the row. A revert that stops spend above break-even goes ahead now and gets its outcome read on a clean window after the peak. An extend waits until after the peak, so it can be read and does not cut or raise bids in the highest-traffic week.

**Rollback data.** When a change's rollback rule names a level the data does not cover (for example campaign orders for a placement change, with only placement rows supplied), list that data as missing on the `wait` row.

**Readiness.** No follow-up row is `APPROVAL_READY` without account, marketplace, entity IDs, before, approved, live, and proposed values, readback status, verdict, the windows and metrics used, approval text, preflight, readback, and 3, 7, and 14-day monitoring with a rollback rule, plus a live preflight that matched.

## Lessons

A lesson is a pattern that should change how the next review or the originating skill behaves.

- **Process lessons** (a readback was skipped, changes were stacked, a preflight missed a negative) need one clear case. They are facts about how the work was done.
- **Performance lessons** ("30% bid-downs on exact keywords kept orders") need two or more changes of the same type, with the same verdict, on different entities. One change is a `single observation`; list it, but do not turn it into a rule.
- Never write a lesson from an `inconclusive` or `needs more data` change.
- Every lesson names its evidence (change IDs), the skill or step it should change, and a confidence label.

## Common Mistakes This Skill Blocks

- Calling a bid-up a success because ACoS improved on 4 orders.
- Reading orders from the last 3 days as if they had settled.
- Comparing a 14-day post window with a 30-day pre window, or including the change day.
- Crediting a bid change while the campaign budget also changed.
- Treating "no change in performance" as proof the change was applied.
- Reverting a new keyword that never served instead of finding what blocks it.
- Proposing the next step from the original row's uncapped value instead of the post-change data.
- Writing a rule from one change.
