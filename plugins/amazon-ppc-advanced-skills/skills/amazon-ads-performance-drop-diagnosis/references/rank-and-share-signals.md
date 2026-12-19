# Rank, Impressions, And Share Signals

Use this reference in Flow 4 and Flow 5, after the retail check and before the control-change audit. It covers four keyword-level visibility signals: ad impressions, top-of-search impression share, sponsored keyword rank, and organic keyword rank.

These signals are optional. The diagnosis must still work from standard exports alone. A visibility signal never names a new cause; it raises or lowers confidence in a cause the framework already names (traffic loss, budget or bid change, competitor movement, rank decline, listing or offer weakness, demand shift). When a signal is missing, write `NEEDS_DATA` for it and say where to get it. Never estimate it.

## Contents

- Where Each Signal Comes From
- Minimum Quality Before A Signal Counts
- What Counts As A Real Move
- Reading The Signals Together
- Timing: Which Moved First
- Effect On Cause Labels And Actions
- Output Table

## Where Each Signal Comes From

| Signal | What it measures | Where it comes from | Not the same as |
|---|---|---|---|
| Ad impressions | How often the ad was shown, per campaign, keyword, search term, or placement | Standard Amazon Ads reports (campaign, targeting, search term, placement) | Search volume. Impressions fall when fewer people search and also when the ad wins fewer auctions. |
| Top-of-search impression share | Top-of-search impressions the keyword or campaign received, as a share of the top-of-search impressions it was eligible for. Sponsored Products and Sponsored Brands. | Amazon Ads console: a column in the Sponsored Products targeting report (per keyword) and in the campaign list (per campaign). Unified reporting keeps it at campaign level only. The console holds about 90 days of history, so export it. | Share of all searches, or share against competitors. It is measured against your own eligible impressions. |
| Search term impression share and impression rank | Your share of all advertisers' ad impressions on a search term, and your position among advertisers by that share | Amazon Ads console: Search Term Impression Share report | Sponsored keyword rank. A rank of 1 here means you had the most ad impressions on the term, not that the ad sat in the first slot. |
| Sponsored keyword rank | The position of your ad among the sponsored results for a keyword, at the moment it was checked | A rank tracker export, dated manual checks by the user, or a Live Ads MCP tool that returns a dated keyword rank series. Not in any Amazon Ads report. | Search term impression rank (above). Label which one a number is. |
| Organic keyword rank | The position of the ASIN in the unpaid results for a keyword, at the moment it was checked | A rank tracker export, dated manual checks by the user, or a Live Ads MCP tool that returns a dated keyword rank series. Not in any Amazon Ads report or Brand Analytics report. | BSR (a product's sales rank in a category) or Search Query Performance share (a share of impressions, clicks, and purchases, paid and unpaid together). |
| Search Query Performance share | Brand share of impressions, clicks, cart adds, and purchases per search query, paid and unpaid together, with query volume | Brand Analytics (brand-registered sellers), closed weekly or longer periods | Rank. Use it as the demand denominator; see the share table in [platform-change-calendar.md](platform-change-calendar.md). |

Rules for sources:

- Do not name a rank tracker or any other vendor. Write `rank tracker export`, `manual rank check`, or `Live Ads MCP`.
- A Live Ads MCP may or may not return keyword rank. Use rank from it only when a tool actually returns dated positions for the keyword, ASIN, and marketplace in scope. Record the tool, the dates covered, and the freshness. If no tool returns it, the signal is `NEEDS_DATA`; do not assume the server has it.
- Never derive keyword rank from BSR, from ad impressions, from impression share, or from Search Query Performance. Those are different measurements.
- Never fill in a rank, a share, or an impression count from memory, from a typical value, or from a neighbouring keyword.

## Minimum Quality Before A Signal Counts

Rank is a sample: it changes with time of day, device, delivery location, and whether the campaign was in budget when the check ran. Treat it as noisy.

| Check | Rule | If it fails |
|---|---|---|
| Dated | Every rank and share value carries a date or a window | Snapshot only: it can support a watch item, never a trend |
| Both windows | The signal exists for the baseline and the drop window | `NEEDS_DATA` for the comparison; show the one value as context |
| Enough rank checks | At least 4 dated checks per keyword in each 7-day window (8 in a 14-day window). Compare window medians, not single days. | `NEEDS_DATA`: too few checks to compare |
| Same scope | Same marketplace, same keyword text, same ASIN in both windows. For variation families, say which child held the position; the family can swap the child shown. | Lower confidence, or `NEEDS_DATA` when the ASIN changed |
| Enough impressions | A keyword needs at least 1,000 ad impressions in the baseline window before its impression or share move is read | Low sample: show, do not interpret |
| Keyword matters | Read rank and share only on keywords that carry at least 5% of the ASIN's baseline ad orders or clicks, or that the user names as priority keywords | Skip, or list as context |
| Unranked values | `not found`, blank, or `>N` (outside the tracked depth) is not zero and not a number | Unranked in both windows: no signal. Ranked to unranked: a real move. A blank is `NEEDS_DATA` unless the source says the keyword was checked and not found; do not read a blank as unranked. |
| Share shown as a floor | A share shown as blank, `-`, or `<5%` is unknown, not zero | `NEEDS_DATA` for that window |

Impressions, impression share, and rank are not affected by attribution lag, so they can be read through T-1 as an early warning. Impressions can still shift for about 3 days while invalid traffic is filtered. Orders, sales, and conversion rate still need windows that end at T-3.

## What Counts As A Real Move

Defaults; user-provided thresholds override them.

| Signal | Real move | Otherwise |
|---|---|---|
| Ad impressions per day | Change of 20% or more | Flat |
| Top-of-search impression share | Change of 5 percentage points or more | Flat |
| Search term impression share | Change of 5 percentage points or more | Flat |
| Sponsored or organic rank (window median) | Crosses a boundary (top 4, top 10, or the first page), or moves by 5 or more positions | Flat |
| Search Query Performance share | Use the noise rules in the calendar reference: more than about 2 points, 2-3 consecutive weeks | Flat |

A lower rank number is a better position. Say "fell from 8 to 19", not "rank increased".

## Reading The Signals Together

Read each priority keyword on its own row, then look for the same pattern across keywords. One keyword moving is a keyword problem; every keyword moving in the same week points to the account, the listing, or the market.

| Ad impressions | Top-of-search share | Sponsored rank | Organic rank | Read | Cause it supports | Check next |
|---|---|---|---|---|---|---|
| Down | Down | Down or unknown | Flat | The ads limited themselves: budget ran out, bid or placement adjustment was cut, or something was paused | Budget or bid change; traffic loss | Control-change audit and budget status for the campaign |
| Down | Down | Down | Flat, and search term impression share also down with CPC up | Competitors are winning more of the auctions | Competitor movement; CPC increase | Search Term Impression Share report; competitor price and offer |
| Down | Flat | Flat | Flat | Fewer searches. The ad held its share of a smaller pool. | Demand or seasonality shift | Search Query Performance volume, event calendar |
| Flat | Flat | Flat | Down | Organic position slipped without an ads change. Total sales fall while ad sales hold. | Rank decline from listing, offer, stock, reviews, or a competitor | Retail check, title and listing changes, competitor movement. Do not raise bids first. |
| Down | Down | Down | Down | Ads and organic both lost visibility in the same window | Ads loss and rank decline reinforcing each other, or one retail cause behind both | Timing section below; retail check before any ads conclusion |
| Flat | Flat | Flat | Flat, clicks down | The ad is shown as often but chosen less | Listing or offer weakness on the search result: price, main image, rating, delivery badge, coupon | Retail check; competitor offers |
| Flat | Flat | Flat | Flat, clicks flat, orders down | Visibility is not the problem | Conversion-rate decline: offer, coupon, price, reviews, stock | Retail check, sessions and unit session percentage |
| Flat or down | Flat | Flat | Up, total sales flat | Organic sales replaced ad sales | Not a business drop; ad-attributed sales moved | Total sales before any action |
| Near zero | Near zero | Unranked | Unranked, on every keyword at once | The listing or the ads stopped being shown | Suppression, stockout, lost Featured Offer, or a billing stop | Listing status, stock, Featured Offer, account billing. Check before anything else. |
| Up | Up | Up | Any, orders down | More visibility, fewer orders | Conversion-rate decline or poorer traffic mix | Placement and search term mix, retail check |

When a row needs a signal that is missing, give the reads that remain possible and name the missing signal as `NEEDS_DATA`. Example: impressions and top-of-search share both fell but the Search Term Impression Share report is missing, so the ads lost top-of-search exposure, and whether competitors also gained cannot be told.

## Timing: Which Moved First

The order of events decides the direction of cause. It needs dated daily values, not window medians.

- Ad impressions or top-of-search share fell first, total units fell next, organic rank slipped after: the ads loss likely cost organic position.
- Organic rank slipped first while ad impressions and share held, then click-through or conversion fell: the rank loss likely weakened the ads.
- A retail event (price change, coupon end, stockout, title rewrite, new critical review) came before both: the retail event is the likely cause of both.
- Only window medians or totals are available: say the signals moved in the same window and that the order cannot be determined. Do not pick a direction.

## Effect On Cause Labels And Actions

- A visibility pattern that matches a dated control change raises that cause by one step (for example `Directional` to `Likely`). It reaches `Confirmed` only when the dated order of events is known and no competing retail cause is open.
- A visibility pattern that contradicts a suspected cause lowers it. Example: a budget cut is suspected, but impressions and top-of-search share on the campaign's main keywords stayed flat; the budget cut is `Rejected` or `Directional` for those keywords.
- With a competing cause open in the same window (a coupon ending, a price change), keep both, and split the loss with bridge math: traffic effect from clicks, conversion effect from conversion rate.
- A rank or share drop never passes an action gate by itself. A bid, budget, or placement increase to win back rank must still pass the bid or budget increase gate, the inventory gate, and the sample thresholds. If the organic slip has a retail cause, fix that first; more ad spend into a weaker offer is `Blocked`.
- Missing rank or share data does not block a diagnosis that the standard reports already support. It limits what can be said about visibility and about the direction of cause. Say so in one line.

## Output Table

One row per priority keyword, values as baseline then drop window. Keep it to the keywords that matter; summarize the rest as a count.

| Keyword | ASIN | Campaign ID | Ad impressions/day | Top-of-search share | Sponsored rank | Organic rank | Source and coverage | Read | Effect on cause |
|---|---|---|---|---|---|---|---|---|---|
| | | | base > drop (% change) | base > drop (points) | median base > drop, or `NEEDS_DATA` | median base > drop, or `NEEDS_DATA` | report or rank source, dates, number of checks | row from the table above | raises / lowers / no effect, and which cause |

Below the table, list each `NEEDS_DATA` signal once with where to get it.
