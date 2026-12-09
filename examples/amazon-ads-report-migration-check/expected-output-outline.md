# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Deadline And Source Status**
   - Today 2026-12-06; 11 days to 17 Dec 2026 (no new or edited legacy reports), 42 to 17 Jan 2027 (warning phase), 56 to 31 Jan 2027 (pages, schedules, and history deleted).
   - Dates are Amazon's, relayed by trade press, "subject to change"; check the banner; plan to the earlier date if it differs.
   - Whether schedules keep running after 17 Dec is `NEEDS_CONFIRMATION`.

2. **Report Inventory**
   - R-01 `MIGRATES` (Search Term template), 1 open column (units).
   - R-02 `MIGRATES_WITH_CHANGES`: keyword-level top-of-search impression share lost (campaign level only).
   - R-03 `NO_EQUIVALENT_YET` (SP budget report); migration fails for it.
   - R-04 `MIGRATES` (Placement template); "Placement" becomes "Placement classification"; confirm row labels.
   - R-05 `MIGRATES_WITH_CHANGES`: Sponsored Brands moves from conversion date to traffic date; daily values move.
   - R-06 `NO_EQUIVALENT_YET` (SP prompt report).
   - R-07 `NEEDS_CONFIRMATION`: no source names a unified equivalent.
   - R-08 `NOT_AUTO_MIGRATED`: paused, created and last run more than 24 months ago, used by nothing; no action needed.

3. **Column Map**
   - Spend to Total cost, 7 Day Total Sales to Sales, 7 Day Total Orders to Purchases, Advertised and Other SKU Sales to Sales (promoted) and Sales (halo): `CONFIRMED_BY_VALUES` for this account's Sponsored Products only, with the map's source label kept. Sponsored Brands spend stays `NEEDS_CONFIRMATION`.
   - SB daily Date: `NEEDS_CONFIRMATION` name, with the traffic-date meaning change filled in.
   - 7 Day Total Units (#): `NEEDS_CONFIRMATION`; no name offered as fact.
   - Match Type to Targeting match type (values change case); Customer Search Term to Search term; Placement to Placement classification.
   - Top-of-search Impression Share (keyword level): `LEVEL_LOSS`.
   - SB 14 Day Total Sales and Orders: `MEANING_CHANGED` (traffic date).
   - CTR, CPC, ACoS, CVR: `RECOMPUTE`.

4. **Reconciliation**
   - Scope: TC-SP-Brand rows dropped from the unified file before comparing.
   - Impressions, clicks, spend match exactly; sales +1.35%, purchases +1.54%, promoted +1.41%, halo 0%; all within tolerance.
   - The one row outside tolerance ("self watering planter") is restatement: different pull dates.
   - Halo split check passes on every row.

5. **Export Before Deletion**
   - P1 by 17 Dec: run the migration tool and read the status column (R-03 and R-06 expected to fail); create and download a one-off R-02 targeting report with keyword-level top-of-search share for the longest available range; run one-off R-03 (1 to 16 Dec) and R-06 (30 Nov to 16 Dec) reports from each last scheduled run to the freeze, because schedules after 17 Dec are unconfirmed; fix any other failed report by editing it before the freeze.
   - P2 by 30 Jan at the latest (aim 17 Jan): download all History files for R-02, R-03, R-06, R-07, and R-05; confirm units and R-07 in the unified builder; export daily BFCM 2025 results from unified reporting before they pass the 15-month daily limit (about end of Feb 2027).
   - P3: update sheet formulas to unified names; recompute ratios; rebuild the daily dashboard history from unified reporting only, without splicing in legacy SB days; feed the skills the unified columns.

6. **Downstream Updates**
   - Weekly PPC sheet, rank tracking sheet (no keyword-level share going forward), finance review (no budget report yet), daily dashboard (traffic date), placement review and wasted-spend triage inputs.

7. **Missing Data / Confirm In Console**
   - Banner date, schedule behaviour after 17 Dec, units metric name, R-07 equivalent, "See details" dropped-field list, unified daily history limit.

No account changes; every item is a user task.
