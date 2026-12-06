# Placement Rules

Formulas, thresholds, label mapping, and edge cases for `amazon-placement-optimization-review`. Defaults are starting points; state any threshold the operator changes.

## Formulas

```text
cvr_p               = orders / clicks
avg_cpc_p           = spend / clicks
rpc_p               = attributed sales / clicks
acos_p              = spend / sales
affordable_cpc_p    = rpc_p x target_acos            (or x stop_loss_acos for launch and rank push)
break_even_cpc_p    = rpc_p x break_even_acos
cpc_to_affordable_p = avg_cpc_p / affordable_cpc_p

current_multiplier  = 1 + current_modifier
uncapped_multiplier = current_multiplier x (affordable_cpc_p / avg_cpc_p)
proposed_multiplier = uncapped_multiplier, limited to
                        current_multiplier x 0.70   (down, 10 or more orders)
                        current_multiplier x 0.85   (down, 3 to 9 orders)
                        current_multiplier x 1.20   (up, 10 or more orders)
                        current_multiplier x 0.80 or x 1.20 (protected, with reason and owner confirmation)
proposed_modifier   = proposed_multiplier - 1, rounded to a whole percent, floor 0%, ceiling 900%
expected_cpc_after  = avg_cpc_p x (proposed_multiplier / current_multiplier)
```

`uncapped_modifier` is `uncapped_multiplier - 1`, shown as computed even when it is below 0% (for example `-4% (below the 0% floor)`). When it is below 0%, the placement needs a lower base bid, which this skill does not propose: add the routed `investigate` row from gate 6.

`expected_cpc_after` assumes paid CPC moves in proportion to the effective bid. It is an estimate; the 7-day check confirms it. A modifier change also shifts which auctions the campaign wins, so placement CVR after the change is not the CVR that sized it.

## Possible Maximum Bid

```text
max_bid_multiplier = (1 + modifier) x strategy_uplift
strategy_uplift    = 1.0 for fixed bids and dynamic down only
                     2.0 on Top of Search and 1.5 elsewhere for dynamic up and down
```

The up-and-down figures are the limits Amazon's dynamic bidding help has described (up to 100% on Top of Search, up to 50% on other placements). Check the current help page before quoting them to a client. Report the multiplier for each changed placement before and after, so the reviewer sees how far above the base bid a click can go.

## Sample Thresholds Per Placement

| Decision | Minimum in that campaign and placement |
|---|---|
| Any modifier change | 30 clicks and 3 orders |
| Modifier increase | 30 clicks and 10 orders |
| Off-Amazon setting change on efficiency | 30 clicks and 3 orders |
| Off-Amazon setting change on zero orders | Both zero-order gates in the shared thresholds |

Below the threshold for its direction, the placement is `insufficient data`. A campaign where every placement is short is marked `insufficient data` as a whole. Do not pool placements or campaigns.

Zero-order baseline CVR: use the advertised ASIN's on-Amazon CVR in non-brand campaigns of the same ad type. Leave brand defense out, because its high CVR would lower the click gate.

## Bands

| `cpc_to_affordable_p` | Decision |
|---|---|
| above 1.10 | `modifier_decrease` (or `off_amazon_setting` to limit, for Off Amazon) |
| 0.85 to 1.10 | `hold` |
| below 0.85 | `modifier_increase` candidate, if every increase gate passes |

## Gates, In Order

1. **Label mapped.** Unknown labels are listed, not used.
2. **Sample threshold** for the direction.
3. **Protected role.**
   - Brand defense, own-ASIN defense: `hold` unless the user asks for a change and gives a reason. Low CPC on branded Top of Search is normal and is not a reason to raise it.
   - Launch: use the launch stop-loss ACoS in place of target ACoS.
   - Rank push: needs the keyword it is pushing, a stop-loss ACoS, and a reason. Without them, `NEEDS_DATA`. With them, judge against the stop-loss and cap at 20% per step with owner confirmation.
4. **Band.**
5. **Weak placement guard.** No Top of Search increase when Top of Search CVR is below the campaign's average on-Amazon CVR or Top of Search is above its band. This is the "raise Top of Search for rank" trap: a higher modifier on a placement that converts worse buys more of the clicks that lose money.
6. **The 0% floor.** A placement over its band with a 0% modifier cannot be cut by the modifier, and a decrease whose uncapped modifier is below 0% cannot finish the job by the modifier alone. Add an `investigate` row routed to `amazon-revenue-per-click-bid-check`. If the operator later lowers base bids by `d`, the modifier that keeps another placement's effective bid unchanged is `(1 + modifier) / (1 - d) - 1`; recompute any proposed modifier in the same campaign after the base-bid change.
7. **Bidding strategy.** Under dynamic up and down, a placement above its band (`cpc_to_affordable_p` above 1.10, against the affordable CPC the row uses: the stop-loss for launch and rank push) gets an `investigate` row for the strategy (for example, moving to dynamic down only) alongside any modifier row. Changing the strategy is the operator's call; this skill does not propose it as a write.
8. **Increase gates.** Campaign out of budget on more than half the days: `BLOCKED`, route to `amazon-budget-reallocation-planner`. Advertised ASIN days of supply below `max(45, lead time + 14)` or unknown: `BLOCKED` or `NEEDS_DATA`.
9. **Decreases first.** One change per placement per cycle. If a campaign has a qualifying modifier decrease and modifier increase, the increase waits for the decrease's 7-day check, so the monitoring can tell which change did what. An off-Amazon setting change does not delay an on-Amazon modifier change: the Off Amazon row is measured separately.

## Placement Label Mapping

Exports name placements differently by date, console, and API version. Map by meaning and list the labels found.

| Bucket | Labels seen in exports |
|---|---|
| Top of Search | "Top of search (first page)", "Top of Search on-Amazon" |
| Rest of Search | "Rest of search", "Other on-Amazon" |
| Product Pages | "Product pages", "Detail Page on-Amazon" |
| Amazon Business | "Amazon Business" (has its own bid adjustment where offered; same rules) |
| Off Amazon | "Off Amazon" |

Reported but not confirmed against Amazon's own help as of December 2026: on-Amazon labels were renamed in 2026, and "Other on-Amazon" may include more than rest-of-search results (for example creator storefronts on Amazon). When the export uses "Other on-Amazon", say the bucket may be wider than Rest of Search and lower confidence on its rows.

## Off-Amazon Placements

What is known (Amazon announcements and trade coverage, 2026; verify against the current Amazon Ads help page "Understand Sponsored Products off-Amazon advertising"):

- From 10 August 2026, Sponsored Products campaigns are enrolled in off-Amazon placements (creator content and other publisher sites and apps) by default, at existing bids and budgets. Availability differs by marketplace.
- Campaign setting: "Increase reach" (default) or "Limit off-Amazon spend". Limiting lowers delivery; it does not stop it.
- Placement bid adjustments do not apply off Amazon. The base bid and the bidding strategy do.
- US advertisers can set it in bulk through an "Off-Amazon ad serving" column on the Campaign row of Sponsored Products bulksheets (added June 2026). Read the accepted values from a fresh bulksheet download.
- Specific creators can be excluded in the console. The placement report does not break out creators, so this skill does not recommend exclusions.

Decision table, per campaign:

| Situation | Row |
|---|---|
| Window ends before 10 August 2026 | Not applicable; say so |
| Setting "Increase reach" or unknown, window includes days from 10 August 2026, no Off Amazon row | `NEEDS_DATA`: re-pull the placement report including off-Amazon placements |
| Off Amazon row below 30 clicks, or 1-2 orders | `hold`, low sample |
| 3 or more orders, CPC vs affordable above 1.10 | `off_amazon_setting` to "Limit off-Amazon spend", `APPROVAL_REQUIRED` |
| Zero orders, both zero-order gates pass | `off_amazon_setting` to "Limit off-Amazon spend", `APPROVAL_REQUIRED` |
| CPC vs affordable at or below 1.10 | `hold`, keep "Increase reach" |
| Already "Limit off-Amazon spend" | `hold`; reconsider only if the row turns efficient with 10 or more orders |
| Brand defense campaign | Same tests; brand protection covers on-Amazon branded search, not off-Amazon reach |

Off-Amazon sales are attributed like other Sponsored Products sales, but the shopper arrives from outside Amazon. Judge the row on the same settled window; do not read a week of off-Amazon data as a trend.

## Monitoring

| Check | Modifier change | Off-Amazon setting change | Rollback rule |
|---|---|---|---|
| 3 days | Readback shows the new modifier; placement impressions still flowing | Readback shows the new setting | Placement impressions down more than 60% on a decrease of 30% or less: restore the previous modifier and investigate. |
| 7 days | Placement CPC moved toward `expected_cpc_after` | Off Amazon spend share fell; it will not reach zero | CPC did not move: check bidding strategy before the next step. |
| 14 days | Placement orders, RPC, ACoS versus the window; campaign total orders | Campaign total orders and on-Amazon spend | Campaign orders down more than 25% with ACoS not improved: restore the previous value. |

## Common Mistakes This Skill Blocks

- Raising Top of Search to win rank on a placement that converts worse than the rest.
- Reading a 150% to 100% change as a small tweak (it is a 20% cut in the effective bid).
- Ignoring that dynamic up and down can double Top of Search after the modifier.
- Cutting the Top of Search modifier to reduce off-Amazon spend (modifiers do not reach it).
- Treating a missing Off Amazon row as zero off-Amazon spend.
- Calling "Limit off-Amazon spend" an off switch.
- Changing modifiers from 1-2 orders on a placement, or pooling placements to cross the threshold.
- Inventing bulksheet values for the off-Amazon column.
