# Input Summary

All data is synthetic. The brand `Thistlecove` and the ASINs `B0SYNTH701` to `B0SYNTH703` are invented. Unified column names in `unified-search-term.csv` are illustrative: "Total cost" for spend and the missing units column are set up so the skill has to confirm a mapping by values and leave an absent one open. They are not a claim about Amazon's final field names.

## Scope

- Account `example_us`, US, USD, seller (Sponsored Products lookback 7 days).
- Today: 2026-12-06. Days left: 11 to 17 Dec 2026, 42 to 17 Jan 2027, 56 to 31 Jan 2027.
- Migration tool not run yet. The user has not checked the banner date.

## Report Inventory

| ID | Report | Ad product | State | Created | Last run | Used by |
|---|---|---|---|---|---|---|
| R-01 | Search term, weekly | SP | Active | 2025-03-10 | 2026-11-30 | Weekly PPC sheet; wasted-spend triage |
| R-02 | Targeting with top-of-search share, weekly | SP | Active | 2025-01-15 | 2026-11-30 | Rank tracking sheet |
| R-03 | Budget, monthly | SP | Active | 2025-06-02 | 2026-12-01 | Finance review |
| R-04 | Placement, monthly | SP | Active | 2025-02-01 | 2026-12-01 | Placement review skill |
| R-05 | Keyword, daily | SB | Active | 2025-09-12 | 2026-12-05 | Daily dashboard (day over day) |
| R-06 | Prompts, weekly | SP | Active | 2026-04-06 | 2026-11-30 | Weekly PPC sheet |
| R-07 | Search term impression share, weekly | SP | Active | 2025-04-14 | 2026-11-30 | Share of voice tab |
| R-08 | Advertised product, weekly | SP | Paused | 2024-07-08 | 2024-10-14 | None |

## Exports

- Legacy: History file of R-01, window 2026-11-02 to 2026-11-15, pulled 2026-11-20, filtered to TC-SP-Planter-Exact and TC-SP-Auto. 8 rows.
- Unified: Search Term template, same window, pulled 2026-12-06, all SP campaigns. 10 rows, including 2 rows for TC-SP-Brand that the legacy file does not have.

## Derived Values (matched rows only, TC-SP-Brand dropped)

| Legacy column | Legacy total | Unified column | Unified total | Diff |
|---|---:|---|---:|---:|
| Impressions | 40,600 | Impressions | 40,600 | 0.0% |
| Clicks | 847 | Clicks | 847 | 0.0% |
| Spend | 894.15 | Total cost | 894.15 | 0.0% |
| 7 Day Total Sales | 2,069.34 | Sales | 2,097.33 | +1.35% |
| 7 Day Total Orders (#) | 65 | Purchases | 66 | +1.54% |
| 7 Day Advertised SKU Sales | 1,991.37 | Sales (promoted) | 2,019.36 | +1.41% |
| 7 Day Other SKU Sales | 77.97 | Sales (halo) | 77.97 | 0.0% |
| 7 Day Total Units (#) | 70 | none | n/a | n/a |

The whole sales and orders difference is one row, "self watering planter": +1 purchase, +$27.99 promoted sales (+6.9% on that row). The legacy file was pulled 5 days after the window, the unified one 21 days after, so this is late attribution (restatement). `Sales (promoted)` + `Sales (halo)` = `Sales` on all 10 unified rows.

Including the brand campaign by mistake would show unified spend $958.90 (+7.2%) and sales $2,948.08 (+42.5%), which is a scope error, not a mapping error.
