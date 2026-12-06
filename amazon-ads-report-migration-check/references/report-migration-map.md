# Report Migration Map

Legacy Amazon Ads report pages (Sponsored ads reports, and Display, Video, and Audio campaign reports) are being replaced by unified reporting. This file holds the dates, report-type mapping, and column mapping the skill uses, each with a source label. It is a map of what is known, not a promise: Amazon has moved the dates once and has not published a complete field-by-field rename list.

Last reviewed: 2026-12-06. Refresh this file when Amazon changes the timeline or publishes the field list behind the migration tool's "See details" link.

## Contents

- Source Labels
- Timeline
- Migration Tool Scope
- Report Types
- Column Map: Sponsored Products, Sponsored Brands, Sponsored Display
- Column Map: DVA (formerly DSP)
- What Changes In Meaning
- Unified Reporting Limits
- Confirming A Mapping With The Account's Own Exports
- Sources

## Source Labels

- `Official`: stated on an Amazon Ads page that was loaded directly.
- `Official, relayed`: attributed to an Amazon Ads page or Support Center notice by trade press; the Amazon page itself was not loaded (Amazon help pages render client-side and were not readable when this file was written).
- `Third-party`: reported by agencies, tools, or press only.
- `Unconfirmed`: no source names the unified equivalent. The skill must return `NEEDS_CONFIRMATION` for it, unless the account's own exports confirm it by values.

## Timeline

| Date | Event | Source |
|---|---|---|
| 11 Nov 2025 | Unified reporting open beta | Official |
| 8 Jun 2026 | Unified reporting generally available; manual migration of saved and scheduled reports opens; Amazon first set the legacy sunset for 31 Dec 2026 | Official |
| Sep 2026 | Self-service migration tool ("Start migration" banner on the legacy page) | Official, relayed |
| 17 Dec 2026 | Legacy pages: no new reports and no edits ("read-only") | Official, relayed |
| 17 Jan 2027 | 14-day warning phase begins | Official, relayed |
| 31 Jan 2027 | Legacy pages decommissioned; saved reports, schedules, and report history not migrated or downloaded are deleted, with immediate loss of access | Official, relayed |

Amazon calls the 31 Jan 2027 date "subject to change". Some third-party pages still give 31 Dec 2026. Tell the user to check the banner on their own legacy reports page, and plan to the earlier date when the banner and this file differ.

Not known: whether scheduled legacy reports keep running between 17 Dec 2026 and 31 Jan 2027. Treat it as `NEEDS_CONFIRMATION`; do not promise that a schedule will deliver after 17 Dec.

## Migration Tool Scope

`Official, relayed` unless noted:

- The tool moves only **active** saved or scheduled reports from the **last 24 months**. Amazon does not define "active". Paused, one-off, or older reports are not moved; recreate them by hand if still needed.
- It maps fields to their unified equivalents. Fields with no equivalent are dropped; Amazon lists them behind a "See details" link on the legacy page.
- Metrics can be dropped when the reporting level differs. The one named example: top-of-search impression share is at keyword, target, and campaign level in legacy reports, but campaign level only in unified reporting.
- Migration fails for report types that are not available in unified reporting yet (list below). Hovering over the status in the "Migration status" column shows the failure reason.
- Migrated reports appear on the unified Reporting page. A legacy report can also be copied to start a new one with the same settings.
- Report history (generated files) can be downloaded from History, Actions drop-down, until shutdown.

Because edits stop on 17 Dec 2026, a report that fails migration for a fixable reason (for example an unsupported field) can only be edited before that date.

## Report Types

Unified reporting templates at general availability: Advertised Product, Audience, Converted Product, Geography, Placement, Campaign, Live Events, Search Term, Reach and Frequency (`Official, relayed`). Other reports are built as custom reports from dimensions and metrics.

### Not available in unified reporting yet

`Official, relayed` (Amazon Support Center migration page). Status `NO_EQUIVALENT_YET`; migration fails if selected; export history before deletion:

- Sponsored Products budget report
- Sponsored Products and Sponsored Brands prompt reports
- Sponsored Products video report
- Amazon Business Sponsored Products placement report
- Sponsored Products retailer dimension
- Benchmark report
- Conversion path report
- Pricing transparency report
- Amazon Attribution report
- Industry standard report

`Third-party` only: legacy Sponsored Brands campaigns without ad groups, and Sponsored TV, are also unsupported. Treat as `NEEDS_CONFIRMATION`.

### Legacy type to unified destination

| Legacy report | Unified destination | Status | Note |
|---|---|---|---|
| SP Search term | Search Term template | `MIGRATES` | Column renames below |
| SP Targeting (keywords and product targets) | Custom report with targeting dimensions | `MIGRATES_WITH_CHANGES` | Top-of-search impression share is lost below campaign level |
| SP Advertised product | Advertised Product template | `MIGRATES` | "Advertised ASIN" becomes "Advertised product ID" |
| SP Purchased product | Converted Product template | `MIGRATES` | "Purchased ASIN" becomes "Converted product ID" |
| SP Placement | Placement template | `MIGRATES` | "Placement" becomes "Placement classification"; confirm row labels in a fresh export |
| SP Campaign | Campaign template | `MIGRATES` | Campaign-level top-of-search impression share kept |
| SB Keyword, Search term, Campaign, Placement | Matching template or custom report | `MIGRATES_WITH_CHANGES` | Date basis moves from conversion date to traffic date |
| SD Campaign, Targeting, Advertised product, Purchased product | Matching template or custom report | `MIGRATES` | "Matched target" is an SD dimension |
| SP Search term impression share | Not named in any source | `NEEDS_CONFIRMATION` | Export history until confirmed |
| SP Gross and invalid traffic | Not named in any source | `NEEDS_CONFIRMATION` | Export history until confirmed |
| Any report type not listed here | Not named in any source | `NEEDS_CONFIRMATION` | Check the migration tool's status column |

The template mapping for each row is inferred from template names (`Third-party` strength); the not-available list above is the only report-type statement relayed from Amazon.

## Column Map: Sponsored Products, Sponsored Brands, Sponsored Display

Legacy names use the Sponsored Products seller form (`7 Day`). Vendors and SB/SD use `14 Day`.

| Legacy column | Unified column | Change | Source |
|---|---|---|---|
| Campaign Name, Campaign ID | Campaign name, Campaign ID | Same meaning | Official, relayed |
| Ad Group Name, Ad Group ID | Ad group name, Ad group ID | Same meaning | Official, relayed |
| Portfolio name | Portfolio name | Same meaning | Official, relayed |
| Campaign Status | Campaign delivery status | Renamed | Official, relayed |
| Match Type | Targeting match type | Renamed | Official, relayed |
| Bid optimization | Ad group optimization type | Renamed | Official, relayed |
| Placement | Placement classification | Renamed; row labels may differ | Official, relayed |
| Start Date, End Date | Date range | Renamed | Official, relayed |
| Date (daily time unit) | Not stated as a former name; daily rows exist in unified reporting | `NEEDS_CONFIRMATION`; for legacy SB and DSP the meaning also changes to traffic date | Unconfirmed |
| Advertised ASIN | Advertised product ID | Renamed | Official, relayed |
| Purchased ASIN | Converted product ID | Renamed | Official, relayed |
| Retailer | Site or app | Renamed; SP retailer dimension not available yet | Official, relayed |
| Advertised SKU | Unclear: one source links it to "Advertised product name", and a separate "Advertised product SKU" field has no former name | `NEEDS_CONFIRMATION` | Official, relayed (inconsistent) |
| Customer Search Term | Search term | Dimension exists for SP and SB; former-name link not stated | Third-party |
| Targeting | Targeting | Dimension exists; former-name link not stated | Third-party |
| Impressions | Impressions | Same name | Third-party |
| Clicks | Clicks | Same name | Third-party |
| 7 Day Total Sales / 14 Day Total Sales | Sales | Lookback removed from the name; SP keeps 7 days for sellers, 14 for vendors | Official, relayed |
| 7 Day Total Orders (#) | Purchases | Renamed | Third-party |
| 7 Day Advertised SKU Sales | Sales (promoted) | Renamed | Third-party |
| 7 Day Other SKU Sales | Sales (halo) | Renamed; "Brand Halo" and "Other SKU" merge into halo | Third-party |
| Total Return on Advertising Spend (ROAS) | ROAS | Base ROAS maps to the campaign's default lookback (roas7d sellers, roas14d vendors) | Official, relayed |
| Spend | Not stated. One third-party mock-up shows a "total cost" metric | `NEEDS_CONFIRMATION` | Unconfirmed |
| 7 Day Total Units (#), Advertised and Other SKU Units | Not stated | `NEEDS_CONFIRMATION` | Unconfirmed |
| 7 Day Conversion Rate | Not stated | `RECOMPUTE` from purchases / clicks | Unconfirmed |
| Click-Thru Rate (CTR), Cost Per Click (CPC), Total Advertising Cost of Sales (ACOS) | Not stated | `RECOMPUTE` from base metrics | Unconfirmed |
| Top-of-search Impression Share (keyword or target level) | Campaign level only | `LEVEL_LOSS` | Official, relayed |

Derived ratios (CTR, CPC, CVR, ACoS, ROAS) should be recomputed from base metrics after mapping, never mapped by name alone, because the base metrics they divide may have changed scope.

## Column Map: DVA (formerly DSP)

`Official, relayed` unless noted:

| Legacy column | Unified column | Change |
|---|---|---|
| Order, Order ID | Campaign name, Campaign ID | Renamed |
| Line item, Line item ID | Ad group name, Ad group ID | Renamed |
| Creative, Creative ID | Ad name, Ad ID | Renamed |
| Advertiser ID | Advertiser account ID | Renamed |
| Order budget, Order start date | Campaign budget amount, Campaign start date | Renamed |
| ASIN (conversion) | Converted product ID | Renamed |
| Site | Site or app | Renamed |
| ASIN conversion type | Product relevance | Renamed |
| Total purchases | Purchases | Now includes halo; may read higher |
| Purchases | Purchases (promoted) | Renamed; keeps the old meaning |
| Purchases (BH) | Purchases (halo) | Renamed |
| Purchases (new to brand) | Purchases (new to brand, promoted) | Renamed; keeps the old meaning |
| ROAS | ROAS (promoted) | Renamed; keeps the old meaning. Unified "ROAS" includes halo |
| Detail page views | Detail page views (promoted) | Unified "Detail page views" now includes halo |
| Click-throughs | Clicks | Renamed (Third-party) |
| Pixel conversion metrics | None | Deprecated (Third-party) |

## What Changes In Meaning

A renamed column can still hold different numbers. Check these before comparing any legacy number with a unified one:

- **Date basis.** Unified reporting dates conversions to the click or view (traffic date). Sponsored Products already did. Legacy Sponsored Brands and DSP used conversion date. Totals over a full period mostly agree; daily and weekly values move, most at period edges and in windows of a week or less (`Official, relayed`).
- **Halo in base metrics.** For DVA, base "Purchases", "ROAS", and "Detail page views" now include halo; use the "(promoted)" variants for the old meaning (`Official, relayed`). For SP, legacy "7 Day Total Sales" already included other-SKU sales, so "Sales" should match it; confirm with values.
- **Lookback in the name.** "7 Day"/"14 Day" labels are gone. The window did not change: SP 7 days for sellers, 14 for vendors; SB and SD 14 days.
- **View attribution.** Since 1 Jan 2026, vCPM-billed SB and SD use shopping-signal enhanced last-touch for views; the old method survives as the "(all views)" metric family (`Official`). Use it for year-on-year comparisons that cross that date.
- **Restatement.** Conversion data restates for several weeks after the traffic date (`Third-party`). Compare exports pulled at least 14 days after the window ends, or pulled on the same day.

## Unified Reporting Limits

- Hourly data: 14 days of history (`Official, relayed`).
- Daily or weekly data: 15 months per Amazon's beta notice (`Official, relayed`); one third-party guide says 24 months with a 120-day maximum per daily report. Plan to 15 months until the console confirms more.
- Monthly, yearly, or summary data: up to six years (`Official, relayed`).
- Advertised and converted product fields start 13 Feb 2025; off-Amazon conversions start 27 Jun 2025; earlier dates return blank (`Third-party`).
- Dimensions that do not apply to an ad product return null (`Official, relayed`).

The limit follows the time unit of the data, not the schedule: a weekly-scheduled report with a summary time unit falls under the six-year summary limit; a daily or weekly time unit falls under the 15-month limit. Until the console confirms this, treat daily and weekly baselines older than 15 months as legacy-only.

Anything the user needs at daily grain from before the unified daily limit, or at a level unified reporting does not keep, exists only in legacy files. Those files go on 31 Jan 2027.

## Confirming A Mapping With The Account's Own Exports

A mapping labelled `Unconfirmed` or `Third-party` becomes `CONFIRMED_BY_VALUES` for this account when:

1. A legacy export and a unified export cover the same dates, ad product, and marketplace. Drop rows for campaigns that appear in only one export before comparing, and say so.
2. The two columns' totals over the matched rows agree within 1% for impressions, clicks, and spend, and within 2% for sales and orders, with at least 30 clicks in the compared scope.
3. List every matched row outside the tolerance. When the exports were pulled on different days and the only differences are extra late conversions in the later pull, call them restatement; they do not block confirmation if the totals pass.
4. For halo splits, `Sales (promoted)` + `Sales (halo)` must equal `Sales` on every row, and the promoted and halo totals are checked against the legacy advertised-SKU and other-SKU columns the same way.

A column the unified export does not contain stays `NEEDS_CONFIRMATION`; do not name a likely equivalent as if it were confirmed. Mismatched scope (different campaigns, dates, or date basis) makes the comparison `INCONCLUSIVE`, not a failed mapping.

## Sources

- Amazon Ads, unified reporting general availability: https://advertising.amazon.com/resources/whats-new/streamline-campaign-analysis-with-unified-reporting
- Amazon Ads, unified reporting beta: https://advertising.amazon.com/resources/whats-new/unboxed-2025-campaign-analysis-with-unified-reporting
- Amazon Ads, view attribution update: https://advertising.amazon.com/resources/whats-new/view-attribution-updates-for-amazon-store-ads
- Amazon Ads Support Center, legacy report sunset (client-rendered; not loaded): https://advertising.amazon.com/help/GK3JZZE5QLTF8U8A
- PPC Land, migration page and 31 Jan 2027 date: https://ppc.land/amazon-advertisers-will-lose-unmigrated-reports-on-january-31-2027/
- PPC Land, unified dimensions and former names: https://ppc.land/85-of-amazons-156-unified-report-dimensions-apply-to-sponsored-products/
- PPC Land, halo and renamed metrics: https://ppc.land/amazon-warns-ads-agent-users-that-familiar-metrics-may-show-higher-numbers/
- PPC Land, unified reporting overview: https://ppc.land/unified-reporting/
- Adbrew, report types and metric renames: https://adbrew.io/blog/amazon-advertising-reports
