# Expected Output

## 1. Deadline And Source Status

Today is 2026-12-06. Account `example_us`, US, seller (Sponsored Products lookback 7 days).

| Date | What stops | Days left | Source |
|---|---|---:|---|
| 17 Dec 2026 | New legacy reports and edits to legacy reports | 11 | Official, relayed |
| 17 Jan 2027 | 14-day warning phase begins | 42 | Official, relayed |
| 31 Jan 2027 | Legacy pages, saved reports, schedules, and report history deleted | 56 | Official, relayed |

Amazon calls 31 Jan 2027 "subject to change", and some guides still say 31 Dec 2026. Open the legacy Sponsored ads reports page and read the banner. If it shows an earlier date, use that one for every P2 task below.

Not known: whether scheduled legacy reports keep delivering between 17 Dec and 31 Jan (`NEEDS_CONFIRMATION`). This plan does not rely on them.

Nothing below changes the account. Every row is a task for you.

## 2. Report Inventory

The migration tool moves active saved or scheduled reports from the last 24 months, and fails on report types not yet in unified reporting.

| ID | Legacy report | Status | Unified destination | Lost or changed | Open columns | Task | Priority | Due |
|---|---|---|---|---|---:|---|---|---|
| R-01 | SP search term, weekly | `MIGRATES` | Search Term template | Column renames only | 1 (units) | Migrate; confirm units | P1 / P2 | 17 Dec / 30 Jan |
| R-02 | SP targeting with top-of-search share, weekly | `MIGRATES_WITH_CHANGES` | Custom report with targeting dimensions | Top-of-search impression share kept at campaign level only; keyword level lost | 0 | One-off export now; download History | P1 | 17 Dec |
| R-03 | SP budget, monthly | `NO_EQUIVALENT_YET` | None yet | Whole report | n/a | One-off report from last run to the freeze; download History | P1 / P2 | 17 Dec / 30 Jan |
| R-04 | SP placement, monthly | `MIGRATES` | Placement template | "Placement" becomes "Placement classification"; row labels to confirm | 0 | Migrate; check labels in first unified export | P1 | 17 Dec |
| R-05 | SB keyword, daily | `MIGRATES_WITH_CHANGES` | Custom report or Search Term template for SB | Conversion date becomes traffic date; daily values move | 2 (SB spend, date) | Migrate; download History; rebuild dashboard history from unified | P1 / P2 | 17 Dec / 30 Jan |
| R-06 | SP prompts, weekly | `NO_EQUIVALENT_YET` | None yet | Whole report | n/a | One-off report from last run to the freeze; download History | P1 / P2 | 17 Dec / 30 Jan |
| R-07 | SP search term impression share, weekly | `NEEDS_CONFIRMATION` | Not named in any source | Unknown | 2 | Check the unified builder and the tool's status; download History either way | P2 | 30 Jan |
| R-08 | SP advertised product (old agency), paused | `NOT_AUTO_MIGRATED` | Advertised Product template if ever needed | Paused; created 2024-07-08 and last run 2024-10-14, both outside 24 months | n/a | None: used by nothing. Download History only if you want the old files | none | n/a |

## 3. Column Map

Source labels come from the report migration map. `CONFIRMED_BY_VALUES` holds for this account only, from the reconciliation in section 4.

| Legacy column | In reports | Used by | Unified column | Status | Meaning change | Source |
|---|---|---|---|---|---|---|
| Campaign Name | R-01 to R-06 | All sheets | Campaign name | `CONFIRMED_BY_VALUES` for SP; `SAME_NAME` for SB | None | Official, relayed |
| Ad Group Name | R-01 | Weekly PPC sheet | Ad group name | `CONFIRMED_BY_VALUES` (SP) | None | Official, relayed |
| Customer Search Term | R-01, R-07 | Weekly PPC sheet, triage, share tab | Search term | `CONFIRMED_BY_VALUES` (SP, rows match term for term) | None | Third-party |
| Targeting | R-02, R-05 | Rank sheet, daily dashboard | Targeting | `CONFIRMED_BY_VALUES` for SP (present in the test export); `SAME_NAME` for SB | None | Third-party |
| Match Type | R-02 | Rank sheet | Targeting match type | `RENAMED` | Values change case ("EXACT" to "Exact"); fix lookups | Official, relayed |
| Impressions, Clicks | R-01, R-02 (clicks), R-04, R-05, R-06 | Sheets | Impressions, Clicks | `CONFIRMED_BY_VALUES` for SP; `SAME_NAME` (Third-party) for SB | None | Third-party |
| Spend | R-01, R-02, R-04, R-05, R-06 | Sheets | Total cost | `CONFIRMED_BY_VALUES` for SP only; `NEEDS_CONFIRMATION` for SB (R-05) | None | Unconfirmed in sources; confirmed here for SP by values |
| 7 Day Total Sales | R-01, R-02, R-04, R-06 | Sheets | Sales | `CONFIRMED_BY_VALUES` (SP) | "7 Day" dropped from the name; window still 7 days for sellers | Official, relayed |
| 7 Day Total Orders (#) | R-01, R-04 | Sheets | Purchases | `CONFIRMED_BY_VALUES` (SP) | None | Third-party |
| 7 Day Advertised SKU Sales | R-01 export | Not used | Sales (promoted) | `CONFIRMED_BY_VALUES` (SP) | None | Third-party |
| 7 Day Other SKU Sales | R-01 export | Not used | Sales (halo) | `CONFIRMED_BY_VALUES` (SP) | Brand halo and other SKU merge into halo | Third-party |
| 7 Day Total Units (#) | R-01 | Weekly PPC sheet (units per order) | Not in the unified export | `NEEDS_CONFIRMATION` | Unknown | Unconfirmed |
| Top-of-search Impression Share (keyword) | R-02 | Rank sheet | Campaign level only | `LEVEL_LOSS` | Keyword-level history ends | Official, relayed |
| Placement | R-04 | Placement review skill | Placement classification | `RENAMED` | Row labels may differ; confirm | Official, relayed |
| Date (SB, daily) | R-05 | Daily dashboard | Not stated | `NEEDS_CONFIRMATION` | Conversions dated to the click, not the purchase (traffic date) | Unconfirmed name; meaning change Official, relayed |
| 14 Day Total Sales (SB) | R-05 | Daily dashboard | Sales | `MEANING_CHANGED` | Traffic date; daily values move | Official, relayed |
| 14 Day Total Orders (#) (SB) | R-05 | Daily dashboard | Purchases | `MEANING_CHANGED` | Traffic date | Third-party |
| CTR, CPC, ACoS, conversion rate | Computed in sheet | Weekly PPC sheet | Recompute | `RECOMPUTE` | Divide mapped base metrics | n/a |
| R-03 budget columns, R-06 Prompt | R-03, R-06 | Finance, sheet | None yet | `DROPPED` (report not available) | n/a | Official, relayed |
| R-07 Search Term Impression Rank and Share | R-07 | Share of voice tab | Not named | `NEEDS_CONFIRMATION` | Unknown | Unconfirmed |
| Advertised ASIN, Advertised SKU, Spend, 7 Day Total Sales | R-08 | Nobody | Not needed | n/a | n/a | n/a |

I am not naming a unified units metric. Open the unified report builder, add the units metric if one is offered, export 2026-11-02 to 2026-11-15 for the same two campaigns, and check that it totals 70.

## 4. Reconciliation

Scope: both files cover 2026-11-02 to 2026-11-15, Sponsored Products, US. The unified file also has 2 rows for TC-SP-Brand; the legacy file was filtered to TC-SP-Planter-Exact and TC-SP-Auto, so the brand rows are dropped before comparing. 8 matched rows, 847 clicks.

| Legacy column | Legacy | Unified column | Unified | Diff | Tolerance | Verdict |
|---|---:|---|---:|---:|---:|---|
| Impressions | 40,600 | Impressions | 40,600 | 0.0% | 1% | `CONFIRMED_BY_VALUES` |
| Clicks | 847 | Clicks | 847 | 0.0% | 1% | `CONFIRMED_BY_VALUES` |
| Spend | 894.15 | Total cost | 894.15 | 0.0% | 1% | `CONFIRMED_BY_VALUES` |
| 7 Day Total Sales | 2,069.34 | Sales | 2,097.33 | +1.35% | 2% | `CONFIRMED_BY_VALUES` |
| 7 Day Total Orders (#) | 65 | Purchases | 66 | +1.54% | 2% | `CONFIRMED_BY_VALUES` |
| 7 Day Advertised SKU Sales | 1,991.37 | Sales (promoted) | 2,019.36 | +1.41% | 2% | `CONFIRMED_BY_VALUES` |
| 7 Day Other SKU Sales | 77.97 | Sales (halo) | 77.97 | 0.0% | 2% | `CONFIRMED_BY_VALUES` |
| 7 Day Total Units (#) | 70 | none | n/a | n/a | n/a | `NEEDS_CONFIRMATION` |

Row outside tolerance: "self watering planter" has 1 more purchase and $27.99 more promoted sales in the unified file (+6.9% on that row). The legacy file was pulled 5 days after the window ended and the unified file 21 days after, so this is late attribution, not a mapping difference. `Sales (promoted)` + `Sales (halo)` equals `Sales` on all 10 unified rows.

Had the brand rows been left in, spend would read +7.2% and sales +42.5%. That would be a scope error, not evidence that the mapping is wrong.

## 5. Export Before Deletion

**P1, by 17 Dec 2026 (11 days)**

1. Open the legacy Sponsored ads reports page, read the banner date, click "Start migration", and read the "Migration status" column. Expect R-03 and R-06 to fail (not available yet). R-08 will not move (paused, outside 24 months). If any other report fails, hover for the reason and edit it before 17 Dec; after that it cannot be edited.
2. R-02: create a one-off legacy SP targeting report with Top-of-search Impression Share for the longest date range the page offers, and download it. Unified reporting will only keep this at campaign level.
3. R-03 and R-06: run a one-off report from the day after each last scheduled run up to the freeze (R-03: 1 to 16 Dec; R-06: 30 Nov to 16 Dec), because the schedules may stop after 17 Dec. R-02's one-off in step 2 already covers its gap.

**P2, by 30 Jan 2027 at the latest, since the deletion time on 31 Jan is not stated (aim for 17 Jan, when the warning phase starts)**

4. Download every History file (History, Actions drop-down) for R-02, R-03, R-06, and R-07. Store them with the report ID and date range in the file name.
5. Download R-05 History (daily SB, conversion-date basis). Keep it as an archive; do not mix it with unified days.
6. Confirm the units metric and an R-07 equivalent in the unified report builder (section 3).
7. Export daily SP and SB results for 28 Nov to 1 Dec 2025 from unified reporting. Unified keeps daily data for about 15 months, so these days age out around the end of February 2027, before BFCM 2027 planning.
8. Optional: download R-01 and R-04 History if you want the original column sets for old analyses.

**P3, after migration**

9. Weekly PPC sheet: switch lookups to the unified names in section 3; recompute CTR, CPC, ACoS, and conversion rate from base metrics; keep units per order off until units is confirmed; mark the prompt and share-of-voice tabs as fed by archived files only.
10. Daily dashboard: rebuild the 60-day SB history from unified reporting only. Do not splice legacy conversion-date days with unified traffic-date days; a step in the chart at the switch date would be a reporting artifact, not a sales change.
11. Rank tracking sheet: keyword-level top-of-search share ends with the archive; going forward only campaign level is available.
12. Skills in this repository: feed wasted-spend triage the unified Search Term export (Search term, Total cost, Sales, Purchases) and placement review the Placement template, mapping "Placement classification" labels to Top of Search, Rest of Search, Product Pages, and Off Amazon.

## 6. Downstream Updates

| Consumer | Reports | Change |
|---|---|---|
| Weekly PPC sheet | R-01, R-06, R-07 | Rename lookups; recompute ratios; prompts and share tabs from archive until equivalents exist |
| Rank tracking sheet | R-02 | Keyword-level share history archived; campaign level only from now |
| Finance monthly review | R-03 | No unified budget report yet; use archived files and campaign budget data until one exists |
| Daily dashboard | R-05 | Traffic-date basis; rebuild history from one system |
| Wasted-spend triage, placement review | R-01, R-04 | Unified column names and placement labels |

## 7. Missing Data / Confirm In Console

- Banner date on your legacy reports page.
- Whether schedules still deliver after 17 Dec 2026.
- Unified units metric name and total (expect 70 for the test window).
- Sponsored Brands spend and daily date column names (only Sponsored Products was checked by values).
- Whether unified reporting has a search term impression share report (R-07).
- The "See details" list of dropped fields after running the tool.
- Unified daily history limit in your console (15 months planned; one guide says 24).
- Placement classification labels in the first unified placement export.
