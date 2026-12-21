# Protection And Inventory Gates

Rules for which campaigns are protected from cuts and which ASINs can receive more budget in `amazon-budget-reallocation-planner`.

## Protected Campaigns

A campaign is `protected` when any of these is true:

| Protection | How to identify | Why it is protected |
|---|---|---|
| Brand defense | Role `brand_defense`, or targets branded terms or the brand's own store/brand. | Competitors bid on the brand. Low utilization is spare capacity for spikes, not waste. |
| Own-ASIN defense | Product targets that point at the seller's own ASINs. | Keeps competitor ads off the seller's detail pages. |
| Rank defense | Role `rank_defense`, or the user names keywords where organic rank depends on ad velocity. | A budget cut can cost organic rank that takes weeks to recover. |
| Launch | Role `launch`, or the advertised ASIN is inside its launch window (default 90 days from the launch date). | Launch spend is judged against the launch objective and stop-loss, not mature ACoS. |

When roles are missing, scan campaign names, targeting, and advertised ASINs for brand tokens, own ASINs, and launch dates. Anything that might be protected becomes `NEEDS_DATA` instead of a donor.

### Cutting A Protected Campaign

Only when the user gives a reason that this skill can check, for example a launch over its stop-loss for 7 or more days, or a brand campaign whose terms show no competitor ads in an incrementality test. The row must carry:

- `protected: yes` and the protection reason.
- The user's justification, quoted.
- A risk note: what could be lost (brand impressions to competitors, organic rank, launch velocity) and how fast.
- Owner confirmation in the approval text.
- A step of at most 20% and a 3-day check on the protected metric (brand impression share, organic rank, launch sales velocity).

Without a reason, the protected campaign is listed under **Protected Campaigns** with `hold`, even if it has unused budget.

### Protected Campaigns As Recipients

A protected campaign that is capped is not funded automatically. Brand defense and rank defense can be funded when the user asks; launch campaigns stay inside their launch budget cap.

## Inventory Gate

Applies to every budget increase, per advertised ASIN.

- `days_of_supply         = units_available / avg_daily_units_all_channels`
- `gate_days              = max(45, replenishment_lead_time_days + 14)     (45 if lead time unknown)`
- `added_units_per_day    = sum over increases for that ASIN of (increase / marginal_CPA)`
- `days_of_supply_after   = units_available / (avg_daily_units_all_channels + added_units_per_day)`
- `inventory_cap (spend)  = max(0, units_available / gate_days - avg_daily_units_all_channels) x marginal_CPA`

- Use units sold through all channels, not ad orders alone; organic sales use stock too.
- Ignore decreases on the same ASIN when checking the gate. That keeps the check conservative.
- Inbound stock counts only once it is received and available, unless the user says to count confirmed inbound with an ETA inside the window.

| Result | Status |
|---|---|
| `days_of_supply_after >= gate_days` | Pass. |
| `days_of_supply < gate_days` now | `BLOCKED`. Name what unblocks it, for example inbound received. |
| Inventory missing for the ASIN | `NEEDS_DATA`. |
| Inventory present but lead time missing | Pass at 45 days with lower confidence. |

## Retail Gates

An increase is `BLOCKED` when the advertised ASIN has lost the Featured Offer / Buy Box, the listing is suppressed or inactive, or the price changed sharply in the window. More budget into a listing that cannot convert buys clicks, not sales. Where the data is missing, say so and lower confidence; do not block on missing retail data alone.

## Blocked Growth As A Donor

When an ASIN fails the inventory gate, its campaigns cannot use more budget well. Budget can move away from that ASIN's least efficient campaigns, so the remaining stock sells through its cheapest channel. Keep its most efficient campaign and any protected campaign unchanged.
