# Platform Change Calendar And Share Checks

Use this reference in Flow 1 before bridge math. Many apparent drops in 2025-2026 come from how Amazon measures, reports, or places ads, not from lost demand or from the advertiser's own changes. Treat every entry as a hypothesis to test against the account's own placement, bulksheet, and change-history data, never as an explanation by itself.

Last reviewed: 2026-12-05. Refresh this file when Amazon announces measurement, reporting, or default-on placement changes.

Source labels:

- `Official`: stated on an Amazon Ads page.
- `Official, relayed`: attributed to an Amazon page or notice by trade press; the Amazon page itself was not confirmed.
- `Third-party`: reported by agencies, tools, or press only. Use as a lead, not as evidence.

## Contents

- Calendar Gate
- Dated Calendar
- Tests Per Change
- Report-System Consistency
- Settlement By Ad Type
- Demand, Share, Or Conversion
- Extra False-Positive Checks
- Event Alignment
- Data Preservation

## Calendar Gate

1. List every calendar date that falls inside, or between, the baseline and drop windows, for the marketplace in scope.
2. For each straddled date, run the matching test below and label it `Confirmed`, `Likely`, `Rejected`, or `Missing Data` like any other cause.
3. If a straddled measurement change cannot be tested, the case is at most `Directional` for the affected metrics.
4. Report straddled dates in the Data Reliability And Actionability Gate, even when they are rejected.

## Dated Calendar

Dates are US unless noted.

| Date | Change | Ad types | Expected symptom | Source |
|---|---|---|---|---|
| Early 2025 | SP off-Amazon serving on by default for many campaigns | SP | Spend shifts to lower-intent third-party traffic; CPC and CVR both fall | Third-party |
| Late Jul 2025 | Amazon stops bidding in Google Shopping auctions | All (traffic source) | Fewer external sessions to listings; organic and total sales soften | Third-party |
| 13 Oct 2025 | Amazon-created Virtual Multipack listings go live and can receive auto-targeting spend | SP | Spend on `VMP_` SKUs in the advertised-product report | Third-party |
| 11 Nov 2025 | Unified reporting open beta | All | New metric names and date basis in new exports | Official |
| 1 Jan 2026 | Shorter, "shopping-signal enhanced last-touch" view attribution for vCPM-billed campaigns (23 marketplaces incl. US, CA, UK, DE, JP, IN, AU) | SB, SD (vCPM only) | View-attributed purchases, sales, and ROAS look lower; CPC-billed SB/SD and all SP unaffected | Official |
| 15 Jan 2026 | FBA fee restructure; low-inventory-level fee measured per FNSKU | Retail | Leaner stock, stockouts, lost Featured Offer | Third-party |
| 25 Mar 2026 | Sponsored Prompts (AI shopping assistant prompts) generally available, auto-enrolled, billed per click | SP, SB | Clicks and spend rise with no setup change; budgets cap earlier; separate Prompts report | Official |
| 17 Apr 2026 | 3.5% FBA fuel and logistics surcharge (US, CA) | Retail | Price pass-through lowers CVR | Third-party |
| 8 Jun 2026 | Unified reporting generally available; off-Amazon serving column in US bulksheets | All | Traffic-date basis, halo inside base metrics, renamed metrics | Official, relayed |
| Jun 2026 | "Automate assembled videos" appears enabled on SP campaigns | SP | Creative mix changes with no visible control change | Third-party |
| 27 Jul 2026 | 75-character product title limit, with Amazon rewriting longer titles (global) | Retail, SP relevance | Lost keyword relevance, impressions, and organic rank on terms dropped from the title | Official, relayed |
| 10 Aug 2026 | SP creator-content (off-Amazon) placements, auto-enrolled; not UK | SP | Lower CPC and lower CVR; Top of Search and Product Pages bid adjustments do not apply | Third-party |
| 29 Sep 2026 | Ads Agent and Full-Funnel campaigns (US); DSP renamed DVA | All | One-click changes applied by users; budget pulled toward new campaign types | Official |
| 15 Oct 2026 - 14 Jan 2027 | Holiday peak FBA fees | Retail | Margin and price pressure | Third-party |
| 2 Nov 2026 | AMC new-to-brand columns include modeled conversions | AMC only | AMC NTB figures rise; console unaffected | Official |
| 17 Dec 2026 | Legacy report pages become read-only | All | Legacy reports can no longer be created or edited | Official, relayed |
| 31 Jan 2027 (pending) | Legacy report pages shut and data deleted (moved from 31 Dec 2026) | All | Older baselines lost unless exported | Official, relayed |

No confirmed 2025 change was found to the SP 7-day (sellers) or 14-day (vendors) windows, the SB/SD 14-day click windows, brand-halo rules, match types, close variants, or dynamic bidding. A 2025 drop is more likely retail-side, event timing, or a default-on placement than a reporting artifact.

## Tests Per Change

| Change | Test | Implicates | Clears |
|---|---|---|---|
| vCPM view attribution (1 Jan 2026) | Split SB/SD by cost type; compare on click-only or "(all views)" metrics where available | Drop only in vCPM view-attributed sales | Drop also in CPC campaigns and click-attributed sales |
| Sponsored Prompts (25 Mar 2026, US) | Pull the Prompts report; remove prompt clicks, spend, and sales; recompute CPC, ACoS, and budget pacing | Drop disappears or shrinks after removing prompts; budget cap moved earlier in the day | Prompt spend share is small and stable |
| Off-Amazon and creator placements | Placement report with the off-Amazon line; per-campaign off-Amazon setting from a bulksheet; recompute KPIs on on-Amazon placements only | Off-Amazon spend share rose; CPC fell while CVR fell more | On-Amazon KPIs dropped by the same amount |
| Unified reporting (8 Jun 2026) | Run the report-system consistency check below | Baseline and drop come from different systems or metric scopes | Both windows re-pulled from one system and the drop remains |
| Title limit (27 Jul 2026) | Diff the live title against the pre-July title; check impressions on terms removed from the title | Impressions or organic rank fell on removed terms | Title unchanged or impressions flat on those terms |
| Ads Agent / Full-Funnel (29 Sep 2026) | Change history for one-click recommendation applies and new campaign types sharing budget or portfolio | Budget or bids moved by an applied recommendation before the break | No applies or new campaigns in the control window |
| Virtual Multipacks | Advertised-product report for `VMP_` SKUs | Spend moved to `VMP_` SKUs | None present |
| Fee changes | Price history around 15 Jan and 17 Apr 2026; low-inventory stockouts | Price rose or stock ran out before the CVR break | Price and stock stable |

## Report-System Consistency

Before comparing windows, confirm both come from the same:

- Report system: legacy report pages, unified reporting, or Reporting API v1.
- Metric scope: promoted products only, or including halo. Unified reporting folds brand halo and other-SKU sales into base conversion metrics.
- Date basis: traffic date (click or view day, unified reporting) or conversion date (legacy SB and DSP reports).
- Lookback: unified reporting drops the "7 Day"/"14 Day" labels; SP still uses 7 days for sellers and 14 for vendors, other ad types 14 days.

If any differ, re-pull both windows from one system. Unified reporting caps one daily pull at 120 days; stitch longer ranges and log any API report warnings. Mismatched sources make the case `Non-actionable` for sales, orders, ACoS, and ROAS until re-pulled.

## Settlement By Ad Type

The T-3 anchor removes most lag for seller SP. SB and SD use 14-day attribution, so their orders and sales in the drop window can keep rising after T-3. When the drop is concentrated in SB or SD, either compare same-age snapshots (baseline pulled when it was as old as the drop window is now) or read clicks, impressions, and spend for the last 14 days and label SB/SD sales there `may still rise`. Clicks and impressions can also shift for about 3 days while invalid traffic is filtered, and orders cancelled soon after purchase are deducted later.

## Demand, Share, Or Conversion

PPC-only data cannot tell lost demand from lost share. Add a market denominator when Brand Registry data is available:

- Search Query Performance (Brand Analytics): query volume and brand share of impressions, clicks, cart adds, and purchases per query. Organic and paid combined, closed weekly/monthly/quarterly periods only.
- Search Catalog Performance: the same funnel per ASIN. Judge variation families together; SCP purchases will not match Business Reports Unit Session %.
- Search Term Impression Share/Rank (SP): your share of all SP impressions on a term. This is competitive share.
- Top-of-search impression share (campaign): share of the impressions you were eligible for. This is self-limitation.
- Category benchmarks (US, `crossProgramBenchmarks`): peer CPC, CTR, and CVR by ad format.

Classify:

| Reading | Verdict |
|---|---|
| Query volume down, brand share flat | Demand decline (market) |
| Volume flat, impression share down | Share loss; use the paired IS read next |
| Top-of-search IS down, search-term IS flat | Self-limitation: budget, bid, pause, or stock |
| Both IS metrics down | Competitive or market movement |
| Impression share flat, click share down | Search tile lost (image, title, price, delivery badge); do not raise bids first |
| Click share flat, cart-add or purchase share down | Detail page or offer problem |
| Cart-to-purchase gap on unrelated ASINs at once | Featured Offer loss |
| Share down on every term in the same week | Internal cause |
| Category benchmarks moved the same way | Market-wide; account-specific causes downgraded |
| Organic and ad sales fall together | Listing, offer, or market |
| Only ad sales fall | Campaigns, placements, or measurement |

Noise rules: ignore share moves of about 2 points on queries with a few hundred weekly impressions; require 2-3 consecutive weeks in the same direction; weight shares by query volume; split branded from non-branded. Before blaming competitors, check whether your own stockouts, delistings, or launches moved the denominator.

## Extra False-Positive Checks

Add to the retail and control-change checks:

- Delivery promise shown in main zip codes, and shipping speed versus the SQP median.
- A new one-star review surfaced as the top critical review.
- Negative keywords that block search terms which converted in the last 60 days.
- Automated rules that cut bids in a slow week and feed a downward loop.
- Billing or payment failure: every campaign stops in the same hour.
- Featured Offer % first: ads stop serving without the Featured Offer.

Discipline: write down the suspected cause before changing anything, and allow 7-14 days to judge a fix.

## Event Alignment

Compare event with event, on per-day averages, never a multi-day event total against a normal week. Exclude the pre-event lull and post-event dip from baselines. Recent dates: Prime Day 23-26 Jun 2026 (July and four days in 2025); Prime Big Deal Days 6-7 Oct 2026 (7-8 Oct 2025).

## Data Preservation

Legacy report pages are deleted on 31 Jan 2027. For a full report-by-report plan, use `amazon-ads-report-migration-check`. Export legacy SP, SB, and SD baselines before then, including report types that do not migrate yet (SP/SB prompt, SP video, SP budget, Amazon Business SP placement, conversion path) and keyword-level top-of-search impression share, which unified reporting keeps only at campaign level. Unified reporting keeps hourly data for about 14 days only.

Official Amazon Ads sources:

- View attribution update: https://advertising.amazon.com/resources/whats-new/view-attribution-updates-for-amazon-store-ads
- Sponsored Prompts: https://advertising.amazon.com/resources/whats-new/unboxed-2025-sponsored-products-and-sponsored-brands-prompts
- Unified reporting: https://advertising.amazon.com/en-us/resources/whats-new/unboxed-2025-campaign-analysis-with-unified-reporting/
- Category benchmarks: https://advertising.amazon.com/resources/whats-new/data-driven-decisions-with-new-benchmarks-from-amazon-ads
- Search term impression share: https://advertising.amazon.com/resources/whats-new/search-term-impression-report-sponsored-products
- Top-of-search impression share: https://advertising.amazon.com/resources/whats-new/top-of-search-impression-share-metric
- Ads Agent: https://advertising.amazon.com/en-us/library/news/amazon-ads-agent
