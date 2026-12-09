# Evidence Thresholds

Shared default thresholds for every skill in this repository. The canonical copy is `shared/evidence-thresholds.md`; each skill carries an identical copy at `references/evidence-thresholds.md` so it still works when installed alone. Edit the canonical copy, then run `make sync-shared`.

User-provided thresholds always override these defaults. State which thresholds were used at the top of every output.

## Why Thresholds Rise With The Size Of The Action

Conversion rate and revenue per click come from a small count of orders, so they are noisy. A rough guide to the relative error is `1 / sqrt(orders)`: about 58% at 3 orders, 32% at 10, 22% at 20, 16% at 40. Small, reversible steps can act on less evidence than large ones. Spending more needs more evidence than spending less.

## Data Windows

| Rule | Default |
|---|---|
| Window that judges orders, sales, ACoS, ROAS, or conversion rate | Ends at T-3 (settled data). Ad-attributed sales keep arriving for several days after the click. |
| Window for clicks, impressions, spend, live state | May end at T-1. |
| Default length | 30 complete days for decisions; 60 days for low-volume accounts if price and listing were stable. |
| Peak events (Prime Day, Black Friday to Cyber Monday, big deals) | Excluded from decision windows, or read as a separate window. |
| Attribution window | Sponsored Products: 7-day sales and orders (the default SP report columns). Sponsored Brands and Sponsored Display: 14-day. Use one window per ad type, state it, and never mix windows in one revenue-per-click, ACoS, or before-and-after comparison. |
| Price, coupon, or deal change inside the window | Do not act on blended conversion rate or revenue per click; use post-change days only when they cover at least 14 days and meet the threshold below. |

## Minimum Evidence By Decision

Counts are per entity (keyword, target, search term, or campaign) inside the decision window.

| Decision | Minimum | Below it |
|---|---|---|
| Any conclusion beyond "watch" | 30 clicks and 3 orders | `watch` / `hold`, labelled low sample |
| Small reversible step: harvest to exact at a conservative bid, controlled test, bid decrease of at most 15% | 3 orders (for a bid decrease, 1-2 orders also qualify when the entity passes the zero-order click gate and ACoS is above break-even) | `watch` |
| Bid increase of up to 20%, or bid decrease of up to 30% | 10 orders | Smaller step or `watch` |
| Budget increase on a campaign | 20 orders in the campaign | `hold` with a re-check date |
| Above-break-even "true waste" with orders | 3 orders and ACoS above break-even, or the zero-order click gate below and ACoS above break-even | Efficiency question, not waste |
| Scale (raise bid or budget) on a recommendation from an analysis skill | Same as bid increase or budget increase above | `watch` or controlled test |

If the data has no clicks, every click gate is `NEEDS_DATA`. Order counts alone can support `watch`, a controlled test, or a bid decrease of at most 15%; never a negative, pause, harvest marked better than `NEEDS_DATA`, or increase.

## Zero-Order Waste

Both gates must pass before a zero-order entity is called waste:

- Click gate: `clicks >= max(20, ceil(3 / baseline_CVR))`. At the expected conversion rate the entity should have about three orders by now, so the chance of zero orders by luck is about 5%. Baseline CVR is the advertised ASIN's conversion rate across campaigns of the same ad type, else the account's.
- Lower click gate for clearly irrelevant terms: `clicks >= max(20, ceil(2 / baseline_CVR))` when the term asks for a different product (an accessory the brand does not sell, a wrong size or material). The mismatch is evidence on its own. Never use the lower gate for branded, competitor, or own-ASIN terms, or when relevance is unclear.
- Spend gate: `spend >= 1.5 x target_CPA`, where `target_CPA = price x target ACoS`.

| Zero-order action | Gate |
|---|---|
| Bid decrease | Passes both gates, spend below 2x target CPA |
| Pause (keyword or target) | Passes both gates, spend at or above 2x target CPA, not protected |
| Negative exact | Passes both gates for the search term, not protected |
| Negative phrase | Every covered term irrelevant; the family passes the gates in aggregate; blast radius listed |

## Negative Keyword Guard

Block any negative (exact, phrase, or product target) when the covered traffic has 2 or more orders in the last 30 days, across all campaigns where the data allows. One order: `watch`, controlled test, or bid decrease, not a negative.

## Step Caps

| Change | Default cap per step |
|---|---|
| Bid decrease | 30% with 10 or more orders; 15% with fewer, including zero-order bid-downs |
| Bid increase | 20% |
| Budget decrease | 30% (more only for unused budget that stays above peak daily spend) |
| Budget increase | 30%, and no more than the out-of-budget headroom estimate |
| Protected entity (brand defense, own-ASIN defense, rank defense, launch) | 20%, only with a stated reason and owner confirmation |

A second step on the same entity waits for the 7-day check of the first.

## Bands And Gates Used By More Than One Skill

| Rule | Default |
|---|---|
| Bid check bands (paid CPC vs affordable CPC) | Decrease above 110%; increase candidate below 85%; hold between |
| Budget-capped campaign | Out of budget on more than half the days in the window |
| Inventory gate for any increase | Days of supply at or above `max(45, lead time + 14)`; unknown is `NEEDS_DATA` |
| Launch window | 90 days from launch date; judged against the launch stop-loss, not target ACoS |

## Monitoring

Every proposed change gets 3, 7, and 14-day checks with a rollback rule. Readback confirms the change before monitoring starts.
