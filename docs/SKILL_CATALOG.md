# Skill Catalog

If you are new to the project, start with [FAQ](FAQ.md). The fastest rule is: use the narrowest skill that matches the job, then use `amazon-account-growth-operating-system` to combine findings into a prioritized plan.

## Decision Matrix

| User situation | Start with | Minimum useful data | Why | Main safety blocker |
|---|---|---|---|---|
| Sales, orders, ROAS, TACoS, BSR, CVR, rank, or traffic worsened | `amazon-ads-performance-drop-diagnosis` | Current and baseline windows, campaign metrics, total sales if TACoS matters, BSR, retail readiness, change history; optional keyword impressions, top-of-search impression share, and sponsored and organic keyword rank | Finds what broke and when, before you touch bids or budgets. | Missing comparison windows, BSR, total sales, retail readiness, or change history |
| No obvious drop, want profitable upside | `amazon-growth-opportunity-finder` | Campaign/targeting/search-term data, economics or target ACoS, inventory, Featured Offer / Buy Box, total sales if incrementality matters | Finds what can scale profitably, and what must be fixed first. | Missing margin, inventory, total sales, search terms, or retail readiness |
| Need one weekly account action plan | `amazon-account-growth-operating-system` | Drop findings, growth findings, or raw account data with scope, economics, readiness, and rank context | One ranked action list: protect, fix, grow, monitor. | Conflicting upstream findings or unresolved high-confidence downside risk |
| Search-term cleanup, exact harvesting, or Live harvest preflight | `amazon-search-term-harvest-planner` | Search term report, targeting/keyword map, destination structure, existing exact/negatives, destination feasibility, economics/readiness; live profile and live state when available | Picks search terms ready for exact match. Does not add negatives that cut good traffic. | Missing source/destination map, exact keyword map, current negative map, destination feasibility, live profile, exact IDs, or strategic-role context |
| You want to know your real break-even ACoS and which products lose money after ads | `amazon-break-even-acos-profit-check` | Settlement report (Flat File V2) for whole settlement periods; ad spend per SKU or ASIN for the same dates (SP advertised product report, SB and SD split when available); your landed COGS and inbound cost per SKU; target ACoS, roles, and return policy when available | Break-even ACoS per SKU from settled sales, fees, refunds, and your costs. Says whether a loss comes from ads or from the product. | SKUs with no costs from you; unsplit SB or SD spend that could flip a verdict; under 30 clicks and 3 orders on a SKU's ads; launches inside their stop-loss |
| Spend is too high and you need to know what to cut | `amazon-wasted-spend-triage` | Search term and targeting reports for 30-60 days, campaign structure; margin or break-even ACoS, target ACoS, branded terms, own ASINs, launch dates when available | Puts a dollar figure on true waste. Brand, launch, and low-sample spend are not waste. | Missing margin, protection lists, current bids, or current negatives; terms below the sample threshold |
| Winners run out of budget and you need to fund them without adding spend | `amazon-budget-reallocation-planner` | Campaign report with daily budget, spend, utilization, out-of-budget days or hours; total budget constraint; roles, inventory, margin or target ACoS, and wasted-spend triage output when available | Moves budget from waste into winners that run out of budget. The total stays inside your limit. No money into low stock. | Missing current budgets, out-of-budget data, inventory, roles, or constraint; protected campaigns; ASINs below the inventory gate |
| Bids look too high or too low for what a click earns | `amazon-revenue-per-click-bid-check` | Targeting or keyword report with current bid, clicks, spend, orders, sales; target ACoS; margin or break-even ACoS; roles, bidding strategy, budget pressure, price history, and inventory when available | Affordable CPC = revenue per click x target ACoS. Flags bids above it and proven targets far below it. No change under 30 clicks and 3 orders. | Targets below 30 clicks and 3 orders; zero orders; price changes in the window; protected roles; budget-capped campaigns for bid-ups |
| Placement modifiers look wrong, or off-Amazon spend needs a decision | `amazon-placement-optimization-review` | Placement report by campaign; current placement adjustments, bidding strategy, and off-Amazon setting per campaign; target ACoS; margin, roles, budget pressure, and inventory when available | The same math per placement: Top of Search, Rest of Search, Product Pages, and off-Amazon. | Placements below 30 clicks and 3 orders; missing modifiers, strategy, or Off Amazon row; protected roles; 0% placements over target; budget-capped or low-inventory increases |
| Delivery got faster or slower and you want to know if bids should follow | `amazon-delivery-promise-bid-review` | Delivery-promise checks per ASIN, keyword, and ZIP code (ours and the organic top 10) in 3 or more regions on 2 or more recent days, with earlier checks; keyword or targeting report with current bids; target ACoS; roles, budget pressure, and inventory when available | Compares your delivery promise with the top 10 on the same search. One small bid step only when the promise changed recently. | Fewer than 3 regions or 2 check days; no earlier checks; keywords below 30 clicks and 3 orders (10 orders for an increase); open regional gap; protected roles; budget-capped or low-inventory increases |
| AI prompt ads are charging clicks and you want to know if they pay | `amazon-prompt-ads-audit` | Prompts report and campaign report for the same window and attribution; target ACoS; price and margin per ASIN; roles and listing facts when available | What prompt clicks cost and earn next to the rest of the campaign. Pauses only the prompts that lose money. | Missing Prompts report or campaign row; mixed attribution windows; prompts with 1-2 orders or below the zero-order gates; brand defense |
| You made changes and want to know whether they worked | `amazon-post-change-learning-review` | Change log with before and approved values and dates; current-value export; daily performance per changed entity; account daily totals; target ACoS and margins; change history and events | Checks each change landed, then compares 14 days before and after. Says worked, failed, inconclusive, or needs more data. | Changes not applied or drifted; unsettled windows; below 30 clicks and 3 orders; overlapping changes; peak events, price changes, or market moves |
| Legacy report pages are going away and you need to keep your reports and baselines | `amazon-ads-report-migration-check` | List of old reports you rely on (type, schedule, state, created and last-run dates, columns used, who uses them); one old export; the same dates from unified reporting when available | Says which reports move, what each column is called now, and what to download before 31 January 2027. | Unconfirmed column names; report types not yet in unified reporting; schedules after 17 Dec 2026; missing unified export |
| Live Amazon Ads + product-intelligence review | `amazon-ads-live-review` | Live profile, live campaigns, product ads/ASIN mapping, category/BSR movement, product context, budget changes, snapshots, action goal | Reads the live account through an MCP server and checks product context before proposing changes. | Missing profile, product context, exact IDs, live preflight, approval, or readback |
| Public, demo, or recording-safe optimization output | `case-camouflage-skill` | Source data in private context, tenant-scoped registry, HMAC secret for text-only identifiers, output destination | Hides real brand, product, and campaign names and keeps the numbers exact, so results are safe to share. Never applies changes. | Missing masking registry, HMAC secret, leakage scan, private manifest path, or real-profile dry-run validation |

## 1. Amazon Ads Performance Drop Diagnosis

Folder: `amazon-ads-performance-drop-diagnosis`

Use when performance is worse and the operator needs to know why.

Best for:

- Sales, orders, ROAS, ACoS, TACoS, profit, BSR, rank, traffic, CTR, CPC, or CVR decline.
- Identifying break dates and control changes.
- Diagnosing whether ads, retail readiness, competitors, inventory, price, reviews, or BSR moved first.
- Reading keyword impressions, top-of-search impression share, sponsored rank, and organic rank together when you have them (rank comes from a rank tracker export or your own dated checks; it is not in Amazon Ads reports). Missing signals are marked `NEEDS_DATA`, never guessed.
- Ranking biggest losers by business impact.
- Creating recovery actions only when evidence gates are met.

Key outputs:

- Data reliability and actionability gate.
- Executive verdict.
- Drop timeline.
- Impact summary table.
- Root-cause diagnosis.
- Biggest losers.
- BSR and competitor interpretation.
- Recommended recovery actions.
- Verification plan.

Important guardrail:

Do not recommend bid, budget, negative, pause, or relaunch execution unless the diagnostic action gate supports it.

## 2. Amazon Growth Opportunity Finder

Folder: `amazon-growth-opportunity-finder`

Use when the operator wants to find upside.

Best for:

- Profitable ASINs, campaigns, keywords, search terms, product targets, and placements to scale.
- Search term harvesting.
- Budget-capped winners.
- Underfunded ASINs.
- Good-BSR products with low ad support.
- Product targeting and rank-growth opportunities.
- Retail-readiness blockers that must be fixed before scaling.

Key outputs:

- Executive summary.
- Data coverage and trust.
- Top growth opportunities table.
- Ads-wise findings.
- BSR-wise findings.
- ASIN-level recommendations.
- Campaign and keyword actions.
- Budget reallocation plan.
- Watchlist.
- Questions and missing data.

Important guardrail:

Do not treat low ACoS as automatically good. Check margin, volume, TACoS, total sales, incrementality, BSR response, traffic type, and strategic role.

## 3. Amazon Account Growth Operating System

Folder: `amazon-account-growth-operating-system`

Use when the operator needs one prioritized account action plan.

Best for:

- Combining downside risks and upside opportunities.
- Deciding what to do first.
- Protecting current sales, BSR, rankings, and profit.
- Deciding which ASINs are safe to push.
- Blocking risky scale until retail-readiness issues are fixed.
- Reallocating budget from isolated waste to validated winners.
- Flagging human approval requirements.
- Defining success/failure criteria for every major action.

Key outputs:

- Executive decision summary.
- Single prioritized action queue.
- Protect list.
- Growth list.
- Fix-before-scaling list.
- Budget reallocation plan.
- Weekly operating plan.
- Monitoring rules.
- Human approval required.
- Missing data and confidence notes.

Important guardrail:

The Growth Operating System must preserve the downside skill's actionability gates and the upside skill's evidence thresholds. It should not average conflicting recommendations. It should resolve conflicts by protecting downside first.

## 4. Amazon Search Term Harvest Planner

Folder: `amazon-search-term-harvest-planner`

Use when the operator wants to mine Amazon Ads search terms for exact-match harvesting, controlled tests, source-negative routing, product-target expansion, bid-downs, or watchlist decisions.

Best for:

- Finding search terms ready for exact-match harvesting from auto, broad, phrase, or discovery campaigns.
- Choosing safe destination campaigns and ad groups.
- Avoiding duplicate exact keywords or product targets.
- Deciding whether source negatives are justified.
- Running Live Harvest Review, Preflight / Approval Readiness Review, Execute Approved Rows, or Post-Change Readback / Monitoring Review for search-term-specific actions.
- Separating brand defense, own-ASIN defense, launch/rank-defense, category generic, competitor, and exploratory traffic.
- Producing machine-readable, approval-gated action rows for harvesting and routing.

Key outputs:

- Data coverage and harvest gate.
- Executive summary.
- Search term classification table.
- Harvest action rows.
- Live context section when live reads are used: profile, exact ID resolution, recent drift, product context, and live limitations.
- Write-readiness status for each row: `PLANNING_ONLY`, `NEEDS_DATA`, `BLOCKED`, `APPROVAL_REQUIRED`, or `APPROVAL_READY`.
- Approval, execution, readback, and monitoring status for live-MCP-mode rows.
- Negative and routing decisions.
- Blocked/watchlist terms.
- Monitoring plan.
- Missing data and next pulls.

Important guardrail:

Do not add source negatives just because a term was harvested. Source negatives require safe routing or waste evidence and must not cut brand defense, own-ASIN defense, launch/rank-defense, profitable discovery, or low-sample strategic traffic. No row is `APPROVAL_READY` without exact IDs, current/proposed values, duplicate checks, current negative checks, destination feasibility, approval text, preflight, readback, and monitoring. In Live Ads MCP mode, connection availability is not approval; execution still requires exact row-level approval, live preflight, readback, and monitoring.

## 5. Amazon Wasted Spend Triage

Folder: `amazon-wasted-spend-triage`

Use when the operator asks where ad spend is wasted, what to cut, or how to lower ACoS without cutting brand, own-ASIN, launch, or strategic traffic.

Best for:

- Separating true waste from strategic spend, brand defense, launch support, and low-sample noise.
- Putting a dollar figure on true waste, based on break-even ACoS.
- Choosing the narrowest cut: negative exact, negative phrase with a blast-radius check, bid-down, or pause.
- Flagging protected entities so brand, own-ASIN, and launch traffic is never cut silently.

Key outputs:

- Data coverage and the click, spend, and pause thresholds used.
- Spend summary by bucket with the true-waste figure.
- Spend classification table.
- Action rows (`bid_down`, `negative_exact`, `negative_phrase`, `pause`, `monitor`, `investigate`) with write-readiness status.
- Blocked and protected cuts, so they are not re-added later.
- Watchlist, 7/14-day monitoring plan, and missing data.

Important guardrail:

Nothing is waste until it passes an explicit click and spend threshold. Negatives and pauses on branded, own-ASIN, or launch-tagged entities must carry a protected flag, and every phrase negative lists its blast radius. Feed the output into `amazon-account-growth-operating-system` as the cut and reduce layer.

## 6. Amazon Budget Reallocation Planner

Folder: `amazon-budget-reallocation-planner`

Use when winners run out of budget and the operator wants to fund them by moving budget, not by adding it, or asks which campaigns to cut to fund others.

Best for:

- Finding budget-capped, efficient winners with enough orders and enough stock.
- Separating donors: unused budget, triage-confirmed waste, strategic spend over tolerance, and inventory-blocked growth.
- Keeping the sum of budgets and expected real spend inside a stated constraint, with leftover held in reserve.
- Leaving brand defense, rank defense, and launch campaigns alone unless there is a stated reason and a risk note.

Key outputs:

- Constraint, gates, and thresholds used.
- Budget balance for budgets and real spend.
- Campaign classification and a from-to reallocation table.
- Action rows (`budget_decrease`, `budget_increase`, `hold`, `monitor`, `investigate`) with write-readiness status and execution sequence.
- Protected campaigns, gated recipients, and the reserve waiting for them.
- 3, 7, and 14-day monitoring with rollback rules.

Important guardrail:

No increase into an ASIN with low or unknown inventory, no step above 30%, and no cut on a protected campaign without justification, a risk note, and owner confirmation. Decreases are read back before increases. Use `amazon-wasted-spend-triage` output as the donor evidence when it exists.

## 7. Amazon Revenue Per Click Bid Check

Folder: `amazon-revenue-per-click-bid-check`

Use when an operator asks whether bids are too high or too low, wants bids set from revenue per click, or asks why ACoS is high on specific keywords.

Best for:

- Computing revenue per click, affordable CPC at target ACoS, and break-even CPC per keyword and product target.
- Finding targets paying more per click than they earn, and proven targets bid well below what they can afford.
- Keeping bid changes inside sample thresholds and step caps.

Key outputs:

- Thresholds, bands, and step caps used.
- Bid check table for every target.
- Action rows (`bid_decrease`, `bid_increase`, `hold`, `investigate`) with current, uncapped, and proposed bid, expected CPC after, and write-readiness status.
- Held and routed targets: low sample, zero orders, price changes, protected roles, budget-capped campaigns.
- 3, 7, and 14-day monitoring with rollback rules.

Important guardrail:

No bid change below 30 clicks and 3 orders, no increase below 10 orders, no step above 30% down (15% under 10 orders) or 20% up, and no bid from blended revenue per click across a price change. Zero-order targets go to `amazon-wasted-spend-triage`; bid-ups in budget-capped campaigns go to `amazon-budget-reallocation-planner`.

## 8. Amazon Placement Optimization Review

Folder: `amazon-placement-optimization-review`

Use when an operator asks whether placement adjustments are right, why one placement has high ACoS, whether to raise Top of Search for rank, or whether to limit off-Amazon spend after Sponsored Products campaigns were opted into off-Amazon placements by default on 10 August 2026.

Best for:

- Computing CVR, average CPC, revenue per click, and affordable CPC per campaign and placement.
- Sizing Top of Search, Rest of Search, and Product Pages adjustment changes on the effective bid, with the bidding strategy's uplift shown.
- Deciding "Increase reach" or "Limit off-Amazon spend" per campaign from the Off Amazon row.

Key outputs:

- Thresholds, bands, step caps, and placement label mapping used.
- Placement table for every campaign, with `insufficient data` where the sample is short.
- Action rows (`modifier_increase`, `modifier_decrease`, `off_amazon_setting`, `hold`, `investigate`) with current, uncapped, and proposed modifier or setting, possible maximum bid, and write-readiness status.
- 3, 7, and 14-day monitoring with rollback rules.

Important guardrail:

No change on a placement below 30 clicks and 3 orders, no increase below 10 orders, no step above 30% down (15% under 10 orders) or 20% up on the effective bid, and no Top of Search increase on a placement that converts worse than the rest of the campaign. Placement adjustments do not reach off-Amazon placements. A missing Off Amazon row is `NEEDS_DATA`, not zero.

## 9. Amazon Prompt Ads Audit

Folder: `amazon-prompt-ads-audit`

Use when an operator asks what Amazon's AI shopping prompt ads cost, whether they pay, why spend rose with no setup change, or which prompts to pause. US Sponsored Products and Sponsored Brands campaigns were enrolled automatically and have been billed per prompt click since 25 March 2026.

Best for:

- Reconciling the Prompts report with the campaign report and showing prompt spend share per campaign.
- Comparing prompt CVR, CPC, revenue per click, and ACoS with the rest of the same campaign.
- Deciding keep, hold, or pause for each prompt, and flagging prompts that contradict the listing.

Key outputs:

- Coverage, attribution, and reconciliation result per campaign.
- Prompt cost summary and a prompt table with a decision per prompt.
- Action rows (`pause_prompt`, `keep`, `hold`, `investigate`) with the gate that passed and write-readiness status.
- 3, 7, and 14-day monitoring with rollback rules, including a check for reworded prompts.

Important guardrail:

Prompt spend is part of campaign spend; never add it on top. No pause on 1-2 orders, below the zero-order gates, or with orders unless ACoS is above break-even. No pooling. Amazon documents no campaign-level opt-out and no prompt bid, so the skill does not propose them. A missing Prompts report is `NEEDS_DATA`, not an estimate.

## 10. Amazon Post-Change Learning Review

Folder: `amazon-post-change-learning-review`

Use when an operator asks whether recent bid, budget, placement, negative, or harvest changes worked, wants the 3, 7, and 14-day checks that the other skills promise actually scored, or wants lessons for the next review.

Best for:

- Readback: applied, not applied, drifted, or partially applied.
- Comparing equal windows before and after the change day, with orders settled at T-3, a noise band, and an account control.
- Finding overlapping changes and reading them as a bundle.

Key outputs:

- Readback table and a verdict per change: `worked`, `failed`, `inconclusive`, or `needs more data`.
- Follow-up rows (`keep`, `revert`, `extend`, `wait`, `investigate`) with before, approved, live, and proposed values and write-readiness status.
- Lessons backed by change IDs, and the next check dates.

Important guardrail:

No outcome verdict before 14 settled days, below 30 clicks and 3 orders in either window, or inside the noise band. An increase needs 10 post-window orders to be `worked`. Overlapping changes are `inconclusive`; a failed bundle reverts the later change only. Unchanged performance is never a substitute for readback.

## 11. Amazon Ads Report Migration Check

Folder: `amazon-ads-report-migration-check`

Use when an operator asks which old Sponsored ads or DSP reports will survive the move to unified reporting, what the old columns are called now, what has no new version, what to download, or why old and new numbers differ. Amazon stops new and edited old-style reports on 17 December 2026 and deletes the old pages, schedules, and saved report files on 31 January 2027 (dates relayed from Amazon's migration page; "subject to change").

Best for:

- Sorting old reports into `MIGRATES`, `MIGRATES_WITH_CHANGES`, `NO_EQUIVALENT_YET`, `NOT_AUTO_MIGRATED`, or `NEEDS_CONFIRMATION`.
- Mapping old columns to new names with a source label, and confirming unsourced names by matching totals between exports.
- A dated checklist: P1 before 17 Dec, P2 before 31 Jan, P3 after.

Key outputs:

- Deadline table with days left and source strength.
- Report inventory, column map, and reconciliation.
- Export checklist and updates for sheets, dashboards, and other skills.

Important guardrail:

No new column name is given as fact without a source or a value match; unconfirmed names stay `NEEDS_CONFIRMATION`. Old and new numbers are never compared as a performance change. The skill never runs the migration tool or changes reports.

## 12. Amazon Ads Live Review

Folder: `amazon-ads-live-review`

Use when the operator wants a read-first Amazon Sponsored Products optimization review that can run from static exports or use Live Ads MCP as the Amazon Ads + product-intelligence connection.

Best for:

- Live Optimization Review: current account review, live drift checks, and safer optimization recommendations.
- Product-Aware Growth Review: deciding what to Grow, Fix Before Scaling, Protect, Monitor, or Blocked using Ads and product context together.
- Preflight / Approval Readiness Review: checking whether candidate action rows have exact IDs, current values, product gates, approval text, readback, and monitoring.
- Post-Change Readback / Monitoring Review: confirming approved changes and monitoring early outcomes.
- Inspecting live Sponsored Products campaigns before proposing changes.
- Mapping product ads to ASIN/SKU context.
- Checking product intelligence such as category rank/BSR movement, price, estimated demand, rating/reviews, inventory or availability, Featured Offer / Buy Box, competitor signals, and BSR responsiveness where available.
- Listing live profiless when the target profile is unknown.
- Detecting recent budget changes.
- Detecting live drift since the latest optimization snapshot.
- Reviewing snapshots and changelogs before recommending actions.
- Producing exact, approval-gated action rows.

Key outputs:

- Mode, scope, and data coverage.
- Executive verdict.
- Live state and change review.
- Product intelligence and readiness review.
- Product-aware classifications: `Grow`, `Fix Before Scaling`, `Protect`, `Monitor`, and `Blocked`.
- Read-only findings.
- Proposed action rows.
- Execution gate.
- Readback and monitoring plan.
- Missing data and next reads.

Important guardrail:

This skill does not execute writes by default. Bid, budget, placement, negative, pause, relaunch, or campaign-creation actions require explicit approval, live preflight, exact entity IDs, expected impact and risk, readback, and monitoring.

## 13. Case Camouflage Skill

Folder: `skills/case-camouflage-skill`

Use when Amazon Ads optimization output must be safe for public repos, demos, recordings, user-facing summaries, or eval artifacts while preserving exact metrics and real recommendation logic.

Best for:

- Masking account, profile, product, ASIN, SKU, campaign, ad group, keyword, search-term, target, placement, filename, URL, and source-derived identifiers.
- Keeping analytical grouping/ranking on raw source IDs before display masking.
- Building masked approval packets with immutable non-sensitive action IDs.
- Keeping raw execution payloads in private manifests for a separate approved execution tool.
- Scanning artifacts, logs, metadata, hidden sheets, rationales, and readbacks before release.

Key outputs:

- Masked diagnostics with exact KPIs.
- Masked approval packet rows.
- Private manifest boundary.
- Registry coverage summary with counts only.
- Leakage scan result.
- Production readiness report.

Important guardrail:

Never alter KPIs for privacy and never execute Amazon Ads changes from this skill.

## 14. Amazon Break-Even ACoS Profit Check

Folder: `amazon-break-even-acos-profit-check`

Use when an operator asks what their break-even ACoS is, whether the target ACoS makes money, which products lose money on ads, or what is left after ad spend.

Best for:

- Classifying every settlement line: product sales, taxes, Amazon fees, refunds, account-level costs, reimbursements, and advertising charges.
- Break-even ACoS per SKU from settled money and the seller's own COGS and inbound costs, next to the list-price figure.
- Profit after ads per SKU, with unsplit Sponsored Brands or Display spend tested instead of spread.

Key outputs:

- Settlement reconciliation against the settlement totals.
- Break-even and profit-after-ads tables, one verdict per SKU: `profitable`, `ads_above_break_even`, `losing_after_ads`, `losing_before_ads`, `launch_hold`, or `NEEDS_DATA`.
- Planning rows that send bid, budget, and waste changes to the skills that own them, with break-even ACoS as the ceiling.

Important guardrail:

Costs come only from the seller; a SKU without them is `NEEDS_DATA`. The settlement's advertising line is never counted next to ads-report spend. A SKU that loses money before ads is a price, coupon, COGS, or fee problem, not an ads problem. No ads verdict under 30 clicks and 3 orders, launches are judged against their stop-loss, and the skill never forecasts or changes anything.

## 15. Amazon Delivery Promise Bid Review

Folder: `amazon-delivery-promise-bid-review`

Use when an operator wants to bid harder where delivery is fast, pull back because delivery got slow, understand a conversion change after a stockout or a fulfilment switch, or asks whether Sponsored Products ads can show only to shoppers with fast delivery.

Best for:

- Comparing the delivery promise for the advertised ASIN with the other organic top 10 results, per keyword and ZIP code, from any source of promise checks.
- Telling a stable promise (already in revenue per click) from one that changed inside the ad window.
- Spotting a regional gap and turning it into an inventory question.

Key outputs:

- Coverage, thresholds, and promise source used.
- Delivery position table per ASIN and keyword: `advantage`, `disadvantage`, `level`, or `regional_gap`, with the change and its date.
- Action rows (`delivery_test_up`, `delivery_pullback`, `prioritize`, `inventory_investigate`, `hold`, `investigate`) with current and proposed bid and write-readiness status.
- 3, 7, and 14-day monitoring with promise re-checks and a rollback tied to the promise.

Important guardrail:

Sponsored Products has no delivery-speed or location targeting, and the skill never proposes one. No position from fewer than 3 ZIP codes in 3 regions or fewer than 2 recent check days. No delivery-specific bid step on a stable promise; those keywords go to `amazon-revenue-per-click-bid-check`. Test steps are capped at 15% down (30 clicks and 3 orders) and 10% up (10 orders, with budget and inventory gates). No increase while a regional gap is open, and no conversion forecast.

## Adding More Skills

Use `templates/amazon-ppc-skill-template/` when adding a new skill. New skills should usually be specialist workflows that can feed into `amazon-account-growth-operating-system`.

Good next categories:

- Inventory-aware scaling.
- BSR/rank rescue.
- Placement optimization.
- Brand-defense audit.
- Product-target expansion.
- Launch-readiness PPC planning.
- Standalone post-change learning review.
- Live approval-action verifier.

See [../ROADMAP.md](../ROADMAP.md) for scoped good-first-skill ideas.

## Maintainers

Credit for who authors and maintains each skill. New skill authors add a row in the pull request that introduces the skill. See [Credit And Recognition](../CONTRIBUTING.md#credit-and-recognition).

| Skill | Maintainer |
|---|---|
| `amazon-ads-performance-drop-diagnosis` | Core maintainers |
| `amazon-growth-opportunity-finder` | Core maintainers |
| `amazon-account-growth-operating-system` | Core maintainers |
| `amazon-search-term-harvest-planner` | Core maintainers |
| `amazon-wasted-spend-triage` | Core maintainers |
| `amazon-budget-reallocation-planner` | Core maintainers |
| `amazon-revenue-per-click-bid-check` | Core maintainers |
| `amazon-placement-optimization-review` | Core maintainers |
| `amazon-prompt-ads-audit` | Core maintainers |
| `amazon-post-change-learning-review` | Core maintainers |
| `amazon-ads-report-migration-check` | Core maintainers |
| `amazon-ads-live-review` | Core maintainers |
| `case-camouflage-skill` | Core maintainers |
| `amazon-break-even-acos-profit-check` | Core maintainers |
| `amazon-delivery-promise-bid-review` | Core maintainers |
