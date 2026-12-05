# Expected Output

## Data Coverage, Constraint, And Gates

- Account `example_us`, US, USD, Sponsored Products only. Window 2026-10-30 to 2026-11-28 (30 complete days); the last 3 days before the 2026-12-02 pull are excluded for attribution lag.
- Used: campaign report with out-of-budget days and hours, inventory, wasted-spend triage rows, account context with margins, target ACoS, roles, and launch details.
- Peak event: the window includes Thanksgiving (2026-11-26) and Black Friday (2026-11-27). Spend, out-of-budget hours, and conversion on those days may not repeat, so confidence is lowered for every row.
- Missing: inventory and lead time for `B0SYNTH104`, placement report, hourly spend, total sales (no TACoS), organic rank, change history.
- Mode: standalone. No live Amazon Ads connection was used, so no row is `APPROVAL_READY`; every write row needs live preflight first.

Constraint, read two ways:

1. Sum of daily budgets stays at or below $535.00.
2. Expected real spend does not rise.

Rules applied (no user overrides, so defaults):

- Capped: utilization at least 90% and at least 7 days or 2 hours per day out of budget.
- Recipient: capped, ACoS at or below 25% target, at least 20 orders, inventory gate passes, Featured Offer held, no pending triage rows.
- Increase = min(30% of budget, headroom estimate, inventory cap), rounded down. Decrease at most 30%, rounded up; an unused-budget trim may cut more because it stays above peak spend.
- Marginal CPA = CPA x 1.25.
- Inventory gate: days of supply after the change at or above `max(45, lead time + 14)`.

| ASIN | Days of supply | Gate | Result |
|---|---:|---:|---|
| B0SYNTH101 | 75.0 | 59 | pass |
| B0SYNTH102 | 18.0 | 59 | fail; 600 units inbound, not received |
| B0SYNTH103 | 120.0 | 74 | pass (launch, protected) |
| B0SYNTH104 | missing | 45 | unknown |

Confidence: medium-high for the unused-budget trim; medium for increases (headroom is a ceiling, and hourly spend and placement data are missing); medium for the conquest cut (a bid-down is the better lever).

## Budget Balance

| Line | Daily budget | Real spend per day (est.) |
|---|---:|---:|
| Current total | 535.00 | 462.10 |
| Decreases (R-01 to R-04) | -66.00 | -31.50 |
| Increases (R-05, R-06) | +26.00 | up to +26.00 |
| Reserve (not allocated) | 40.00 | 0 |
| **New total** | **495.00** | **at most 456.60** |

- Budget total: $495.00, $40.00 under the $535.00 cap.
- Real spend: at most -$5.50 per day, so the spend constraint holds even if both recipients spend every added dollar.
- `C-2002` gives $28.00 of budget but $0 of real spend. It is not used to justify any added spend.
- Reserve: $40.00 waits for gated recipients `C-2004` (+$15.00 once its stock clears the gate) and `C-2008` (+$7.00 once inventory is confirmed). The other $18.00 stays unallocated; no other campaign passes the recipient rules.
- Reserve funding must stay within the real-spend slack, not only the budget total. Real-spend slack is only $5.50 per day, so the $22.00 for `C-2004` and `C-2008` cannot be released under the no-more-spend rule. Those increases need the user to accept more real spend or another donor.

## Campaign Classification

| Campaign | ASIN | Budget | Util. | OOB days / hrs | ACoS | Orders | Role | Protected | Why |
|---|---|---:|---:|---|---:|---:|---|---|---|
| C-2001 SP-SKILLET10-EXACT | 101 | 60 | 98.7% | 26 / 7.5 | 20.0% | 197 | recipient | no | Capped, below target, stock passes. |
| C-2009 SP-SKILLET10-PT | 101 | 35 | 96.0% | 24 / 5.0 | 22.0% | 102 | recipient | no | Capped, below target, stock passes. |
| C-2004 SP-SKILLET12-EXACT | 102 | 50 | 100% | 29 / 9.0 | 17.0% | 147 | gated recipient | no | Best ACoS in the account, but 18 days of supply vs 59 gate. |
| C-2008 SP-SCRUBBER-EXACT | 104 | 25 | 100% | 30 / 10.0 | 15.0% | 333 | gated recipient | no | Inventory missing. |
| C-2002 SP-SKILLET10-BROAD | 101 | 80 | 51.2% | 0 / 0 | 31.1% | 88 | donor: unused budget | no | Never ran out; peak day $49.80. |
| C-2003 SP-SKILLET10-AUTO | 101 | 70 | 97.1% | 22 / 3.0 | 45.8% | 99 | donor: isolated waste | no | $390 triage waste; 37.0% ACoS after waste, still above 25% target. |
| C-2007 SP-CONQUEST-RIVALCO | 101 | 45 | 98.9% | 27 / 6.0 | 74.2% | 40 | donor: strategic over tolerance | no | Conquest tolerance 50%, over it for the whole window. |
| C-2010 SP-SKILLET12-AUTO | 102 | 40 | 90.0% | 15 / 2.0 | 32.7% | 55 | donor: blocked growth | no | ASIN 102 fails the stock gate; not its most efficient campaign. |
| C-2005 SP-BRAND-DEFENSE | 101 | 40 | 55.0% | 0 / 0 | 9.0% | 163 | protected | yes (brand defense) | Unused budget is spare capacity for competitor spikes. |
| C-2006 SP-DUTCHOVEN-LAUNCH | 103 | 90 | 92.0% | 6 / 1.5 | 57.5% | 48 | protected | yes (launch) | Above 42% break-even, below 70% stop-loss; at its $90 launch cap. |

## Reallocation Table

| From / to | Campaign | Current | Proposed | Delta | Real spend / day | Reason |
|---|---|---:|---:|---:|---:|---|
| From | C-2002 SP-SKILLET10-BROAD | 80.00 | 52.00 | -28.00 | 0 | Trim to max(41.00 x 1.25, peak 49.80), rounded up. |
| From | C-2003 SP-SKILLET10-AUTO | 70.00 | 57.00 | -13.00 | -11.00 | Daily triage waste $13.00 (390 / 30); paired with T-01 to T-03. |
| From | C-2007 SP-CONQUEST-RIVALCO | 45.00 | 32.00 | -13.00 | -12.50 | 30% step; ACoS 74.2% vs 50% tolerance; paired with T-04 bid-down. |
| From | C-2010 SP-SKILLET12-AUTO | 40.00 | 28.00 | -12.00 | -8.00 | 30% step; route the last 270 units through C-2004 at 17.0% ACoS. |
| To | C-2001 SP-SKILLET10-EXACT | 60.00 | 78.00 | +18.00 | up to +18.00 | min(30% = 18.00, headroom 26.91). |
| To | C-2009 SP-SKILLET10-PT | 35.00 | 43.00 | +8.00 | up to +8.00 | min(30% = 10.50, headroom 8.84), rounded down. |
| To | Reserve | - | 40.00 | +40.00 | 0 | Held for C-2004 and C-2008. |

Inventory check for `B0SYNTH101` (both increases): added units per day = 18.00 / (9.02 x 1.25) + 8.00 / (9.88 x 1.25) = 1.60 + 0.65 = 2.25. Days of supply after = 2,700 / (36 + 2.25) = 70.6, above the 59-day gate. Decreases on the same ASIN are ignored, so the check is conservative.

## Action Rows

All rows: account `example_us`, marketplace US, ad type SP, mode standalone, execution status `not_executed`.

| row_id | action_type | write_readiness | seq | role | protected | campaign_id | current_budget | proposed_budget | delta | real_spend_change_est | inventory_gate_result | funding_source | confidence |
|---|---|---|---:|---|---|---|---:|---:|---:|---:|---|---|---|
| R-01 | budget_decrease | APPROVAL_REQUIRED | 1 | donor: unused budget | no | C-2002 | 80.00 | 52.00 | -28.00 (-35%) | 0 | n/a | - | medium-high |
| R-02 | budget_decrease | APPROVAL_REQUIRED | 1 | donor: isolated waste | no | C-2003 | 70.00 | 57.00 | -13.00 (-18.6%) | -11.00 | n/a | - | medium |
| R-03 | budget_decrease | APPROVAL_REQUIRED | 1 | donor: strategic over tolerance | no | C-2007 | 45.00 | 32.00 | -13.00 (-28.9%) | -12.50 | n/a | - | medium |
| R-04 | budget_decrease | APPROVAL_REQUIRED | 1 | donor: blocked growth | no | C-2010 | 40.00 | 28.00 | -12.00 (-30%) | -8.00 | n/a | - | medium |
| R-05 | budget_increase | APPROVAL_REQUIRED | 2 | recipient | no | C-2001 | 60.00 | 78.00 | +18.00 (+30%) | up to +18.00 | pass: 70.6 days vs 59 | R-01 to R-04 | medium |
| R-06 | budget_increase | APPROVAL_REQUIRED | 2 | recipient | no | C-2009 | 35.00 | 43.00 | +8.00 (+22.9%) | up to +8.00 | pass: 70.6 days vs 59 | R-01 to R-04 | medium |
| R-07 | budget_increase | BLOCKED | - | gated recipient | no | C-2004 | 50.00 | 65.00 | +15.00 (+30%) | - | fail: 18.0 days vs 59 | reserve | medium |
| R-08 | budget_increase | NEEDS_DATA | - | gated recipient | no | C-2008 | 25.00 | 32.00 | +7.00 (+28%) | - | unknown: inventory missing | reserve | low |
| R-09 | hold | PLANNING_ONLY | - | protected | **yes (brand defense)** | C-2005 | 40.00 | 40.00 | 0 | 0 | n/a | - | medium |
| R-10 | monitor | PLANNING_ONLY | - | protected | **yes (launch)** | C-2006 | 90.00 | 90.00 | 0 | 0 | n/a | - | low |

Per-row fields:

- **reason**: as in the Reallocation Table and Campaign Classification.
- **risk**: R-01 none expected, since the new budget is above every day's spend in the window. R-02 the auto campaign loses some discovery reach; harvest candidates may arrive more slowly. R-03 less conquest presence on Rivalco terms; the campaign owner must confirm. R-04 slower 12-inch sales through auto; intended while stock is short. R-05 and R-06 added budget buys lower-intent hours; checked by incremental ACoS.
- **approval_text**: "Approve row R-0n: change the daily budget of <campaign_id> <campaign_name> from <current_budget> to <proposed_budget>." R-02 adds: "Triage rows T-01 to T-03 are approved in the same batch." R-03 adds: "Conquest owner confirms the cut while ACoS is above the 50% tolerance."
- **preflight_checks**: campaign enabled; live budget still equals `current_budget`; recompute the constraint from live budgets; for R-05 and R-06, R-01 to R-04 are read back and inventory for `B0SYNTH101` is still above the gate.
- **readback_checks**: read the daily budget back after the change; report `readback_pending` until it matches.
- **monitoring_3d / 7d / 14d and rollback**: see the Monitoring Plan.

## Protected Campaigns

| Campaign | Why not cut | What would change that |
|---|---|---|
| C-2005 SP-BRAND-DEFENSE | Brand defense. 55% utilization looks like spare budget, but a trim frees $0 of real spend and removes room to respond if competitors bid on `kestrelware`. | A stated reason (for example an incrementality test showing no competitor ads on brand terms), a risk note, brand owner confirmation, and a step of at most 20%. |
| C-2006 SP-DUTCHOVEN-LAUNCH | Launch. ACoS 57.5% is above the 42% mature break-even but below the 70% stop-loss, and the budget sits at the $90 launch cap. Not funded either. | ACoS above 70% for 7 or more days, or the launch owner changing the cap. |

## Gated Recipients And Reserve

| Row | Campaign | Blocker | Unblocks when | Reserve set aside |
|---|---|---|---|---:|
| R-07 | C-2004 SP-SKILLET12-EXACT | 18.0 days of supply vs 59-day gate. Adding budget would sell out before the 600 inbound units arrive (ETA 2026-12-20). | Days of supply after the +$15.00 at or above 59. Inbound alone does not clear it: (270 + 600) / 15 = 58 days, so it also needs more stock (at least 885 units at 15 a day, plus cover for the added budget). Then re-run the gate with live inventory. | 15.00 |
| R-08 | C-2008 SP-SCRUBBER-EXACT | Inventory and lead time missing. | Inventory report shows days of supply after +$7.00 at or above the gate. | 7.00 |

The remaining $18.00 of reserve stays unallocated. `C-2002` (31.1% ACoS, not capped) and `C-2010` (blocked ASIN) do not qualify, and the plan does not spread budget to keep the total at $535.

## Execution Sequence

1. With approval, R-01 to R-04 together. R-02 goes with triage rows T-01 to T-03; R-03 goes with triage row T-04.
2. Read back all four budgets. Recompute the total: $469.00 before increases.
3. Only if all four read back: R-05 and R-06. New total $495.00.
4. If any decrease fails readback, hold both increases and report which row failed.

## Monitoring Plan

| Row | 3-day check | 7-day check | 14-day check | Rollback |
|---|---|---|---|---|
| R-01 | Budget reads back $52.00; out-of-budget hours stay 0. | Out-of-budget hours still 0. | Same. | Restore $80.00 if the campaign runs out of budget on 2 or more days. |
| R-02 | Budget reads back $57.00; T-01 to T-03 terms show $0 spend. | Orders down no more than spend in percent; ACoS moving toward 37% or lower. | ACoS at or below 37%. | Restore to $63.50 if orders fell more than spend, in percent. |
| R-03 | Budget reads back $32.00. | ACoS moving toward 50%; orders down no more than spend in percent. | ACoS at or below 50%, or the owner reviews a negative or pause. | Restore to $38.50 if orders fell more than spend and ACoS did not improve. |
| R-04 | Budget reads back $28.00. | `B0SYNTH102` days of supply not below 15; C-2004 orders steady. | Inbound received; re-check C-2010 for restore. | Restore $40.00 once inbound is received and the gate passes. |
| R-05, R-06 | Budgets read back; out-of-budget hours fell; spend rose. | Incremental ACoS at or below 38% break-even; `B0SYNTH101` days of supply at or above 59. | Incremental ACoS at or below 30% (target x 1.2); orders rose. | Revert to $60.00 / $35.00 if incremental ACoS is above 38% at day 7, or days of supply drop below 59. |
| R-09, R-10 | None. | Brand impression share steady; launch ACoS under 70% and spend under $90 a day. | Launch organic rank trend (needs rank data). | None. |

At every checkpoint, re-check that the sum of live budgets is at or below $535.00.

## Missing Data / Next Pulls

1. Inventory and lead time for `B0SYNTH104`: unblocks R-08.
2. Inbound receipt for `B0SYNTH102`: needed for R-07 and the R-04 restore, but 870 units at 15 a day is 58 days, still under the 59-day gate.
3. Hourly spend: shows whether the missed hours are high-converting afternoons or low-value nights, which sets how much of the headroom estimate is real.
4. Placement report: shows whether R-05 and R-06 would buy more Top of Search or more product-page traffic.
5. Organic rank for `enameled dutch oven`: needed to judge the launch against its objective.
6. Total sales / business report: needed for TACoS before calling the plan profitable at the account level.

No changes were executed. Any write needs approval of exact row IDs, live preflight, readback, and the monitoring above.
