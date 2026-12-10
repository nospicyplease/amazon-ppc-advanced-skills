# Operating Workflow

## Choose A Path

### Path A: Static-Export Workflow

Use this path when the user provides CSVs, pasted tables, screenshots, or summaries.

1. Confirm marketplace, account/profile, currency, timezone, ASIN/campaign scope, current window, and comparison window.
2. Map available exports to the relevant skill:
   - Performance drop: `amazon-ads-performance-drop-diagnosis`.
   - Growth review: `amazon-growth-opportunity-finder`.
   - Search-term harvest: `amazon-search-term-harvest-planner`.
   - Break-even ACoS and profit after ads per SKU: `amazon-break-even-acos-profit-check`.
   - Wasted spend: `amazon-wasted-spend-triage`.
   - Budget reallocation: `amazon-budget-reallocation-planner`.
   - Bid check: `amazon-revenue-per-click-bid-check`.
   - Placements and off-Amazon setting: `amazon-placement-optimization-review`.
   - Did last cycle's changes work: `amazon-post-change-learning-review`.
   - AI prompt ads: `amazon-prompt-ads-audit`.
   - Legacy report pages going away, or legacy and unified numbers disagree: `amazon-ads-report-migration-check`.
   - Delivery promise got faster or slower: `amazon-delivery-promise-bid-review`.
   - Unified plan: `amazon-account-growth-operating-system`.
3. State missing data and confidence limits before recommendations.
4. Produce approval-ready action rows, not live writes.
5. Use examples, evals, and stress tests to review output quality.

Static exports can be stale. Any future live execution still requires approval, preflight, exact IDs, current/proposed values, readback, and monitoring.

### Path B: Live Ads + Product-Intelligence Workflow

Use this path when Live Ads MCP is available.

1. Pick the live-MCP-aware skill:
   - Use `amazon-ads-live-review` for broad live account review, product-aware growth, general preflight, and monitoring.
   - Use `amazon-search-term-harvest-planner` for search-term harvest, source-negative routing, product-target expansion, duplicate checks, and harvest-row execution.
2. Choose the review mode:
   - `Live Optimization Review` for current live account review and drift checks.
   - `Product-Aware Growth Review` for Grow / Fix Before Scaling / Protect / Monitor / Blocked classification.
   - `Live Harvest Review` for search-term-specific live resolution and preflight.
   - `Preflight / Approval Readiness Review` for candidate action rows.
   - `Execute Approved Rows` only after exact row-level approval.
   - `Post-Change Readback / Monitoring Review` after approved changes.
3. Confirm profile. If multiple profiles match, do not assume; ask for selection.
4. Inspect live campaigns, product ads/ASIN mapping, budget changes, targeting or negative changes, live drift, and snapshots.
5. Inspect product intelligence where available: data freshness and quality, ASIN-level controls, category rank/BSR movement, price, estimated demand, rating/reviews, inventory or availability, Featured Offer / Buy Box, competitor signals, seasonality, and recent-change context.
6. Convert findings into classifications and proposed action rows.
7. Do not execute writes during the initial review.
8. Execute only after explicit approval, live preflight, exact entity IDs, current/proposed values, expected impact/risk, product-readiness checks, readback, and monitoring criteria.

If live state differs from an approved row, do not execute without refreshed approval.

## Full Account Review

Use this workflow for a weekly or monthly account review.

If Live Ads MCP is available, `amazon-ads-live-review` can be used before finalizing actions to compare the plan against live Sponsored Products campaign state, product ads/ASIN mapping, product intelligence, recent budget changes, live drift, prior optimization context, and snapshots.

### Step 1: Establish Data Coverage And Freshness

If the baseline and the current window come from different report systems (legacy report pages and unified reporting), run `amazon-ads-report-migration-check` first, or re-pull both windows from one system.

Collect or state missing:

- Marketplace, profile/account, currency, timezone.
- ASIN, campaign, and ad type scope.
- Exact current and comparison windows.
- Amazon Ads data by SP, SB, and SD where available.
- Total sales and orders for TACoS and incrementality.
- BSR history by ASIN and category.
- Inventory, Featured Offer / Buy Box, price, reviews, rating, delivery promise, listing changes, and suppression status.
- Change history for bids, budgets, placements, negatives, product ads, campaigns, portfolios, and automation.

Use T-1 for traffic, spend, and live state. End any window that judges orders, sales, ACoS, or ROAS at T-3: ad-attributed sales for the last 2-3 days are still arriving.

### Step 2: Diagnose Downside

Run or apply `amazon-ads-performance-drop-diagnosis`.

Answer:

- What broke?
- When did it break?
- Which entities created the loss?
- What is the likely cause?
- Is the recommendation action-safe?
- What must be protected before any growth push?

Carry forward:

- Actionability gate.
- Exact windows.
- Break timeline.
- Biggest losers.
- Root-cause confidence.
- Action gates.
- Verification plan.

### Step 3: Identify Upside

Run or apply `amazon-growth-opportunity-finder`.

Answer:

- Which ASINs, campaigns, keywords, search terms, targets, placements, or BSR movements deserve more investment?
- Which opportunities are blocked by inventory, Featured Offer / Buy Box, margin, conversion, reviews, listing, or price?
- Which campaigns are efficient but not incremental?
- Which search terms should be harvested?
- Which waste can fund growth without damaging rank, launch velocity, or defense?

Carry forward:

- Data coverage map.
- Evidence thresholds.
- Commercial-impact score.
- Incrementality checks.
- Retail-readiness gates.
- Action rows.

### Optional Step 3b: Plan Search-Term Harvesting

Run or apply `amazon-search-term-harvest-planner` when search-term exports are available or Live Ads MCP can provide live harvest context and the account needs exact-match harvesting, routing cleanup, product-target expansion, delivery fixes, or negative decisions.

Use it to:

- Classify search terms by harvest readiness, traffic type, strategic role, relevance, economics, and retail-readiness fit.
- Choose exact destination campaigns or mark `Needs Destination`.
- Check duplicate exact keywords, product targets, and existing negatives.
- In Live Ads MCP mode, resolve live profile/entity IDs, inspect current negatives, destination state, product-ad ASIN/SKU context, recent drift, snapshots/changelogs, and product readiness before approval readiness.
- Decide whether source negatives are safe, blocked, or need more data.
- Produce machine-readable action rows with write-readiness statuses: `PLANNING_ONLY`, `NEEDS_DATA`, `BLOCKED`, `APPROVAL_REQUIRED`, or `APPROVAL_READY`.
- Mark a row `APPROVAL_READY` only when exact profile, source, destination, keyword/target/negative IDs where applicable, current/proposed values, duplicate checks, current negative checks, destination feasibility, approval text, preflight checks, readback checks, and monitoring criteria are complete.

Do not add source negatives solely because a term was harvested. Preserve brand defense, own-ASIN defense, launch/rank-defense, profitable discovery, and low-sample strategic traffic unless waste or routing evidence is clear. In Live Ads MCP mode, do not execute "all recommendations"; require exact row IDs, live preflight with matching current values, readback, and monitoring.

### Optional Step 3c: Triage Wasted Spend

Run or apply `amazon-wasted-spend-triage` when spend or ACoS is too high and the operator needs to know what to cut.

Use it to:

- Classify spend as true waste, strategic, brand defense, launch support, or low-sample noise, with the click and spend thresholds stated.
- Put a dollar figure on true waste, separate from strategic overspend.
- Propose the narrowest cut: negative exact, negative phrase with blast radius, bid-down, or pause.
- Flag any cut on a branded, own-ASIN, or launch-tagged entity as protected.

Carry its action rows and blocked cuts into Step 4 so the operating system does not re-add a cut the triage blocked.

### Optional Step 3d: Reallocate Budget

Run or apply `amazon-budget-reallocation-planner` when winners run out of budget and the operator wants to fund them without adding money.

Use it to:

- Find budget-capped, efficient winners whose ASINs pass the inventory gate.
- Size donors from unused budget, Step 3c waste, strategic spend over tolerance, and inventory-blocked growth.
- Keep the sum of budgets and expected real spend inside the stated constraint, with leftover in reserve.
- Leave brand defense, rank defense, and launch campaigns alone unless there is a stated reason and a risk note.

Carry its rows into Step 4 with their execution sequence: decreases read back before increases.

### Optional: Set Break-Even ACoS From Real Costs

Run or apply `amazon-break-even-acos-profit-check` when break-even ACoS or margin per ASIN is missing or is a list-price guess, or the operator asks which products lose money after ads. Use its break-even ACoS per SKU as the margin input for Steps 3c, 3d, and 3e, and do not plan ad scale on a SKU it marks `losing_before_ads`.

### Optional Step 3e: Check Bids Against Revenue Per Click

Run or apply `amazon-revenue-per-click-bid-check` when ACoS is off target on specific keywords, or the operator asks whether bids are too high or too low.

Use it to:

- Compare each target's paid CPC with its affordable CPC (revenue per click x target ACoS) and break-even CPC.
- Propose step-capped bid decreases and increases only above the sample threshold.
- Hand zero-order targets to Step 3c and budget-capped bid-ups to Step 3d.

Carry its rows into Step 4. Do not stack a bid change and a budget change on the same campaign in one cycle without saying which one the monitoring is measuring.

### Optional Step 3f: Review Placements

Run or apply `amazon-placement-optimization-review` when one placement carries the high ACoS, the operator wants to raise Top of Search for rank, or off-Amazon spend needs a decision.

Use it to:

- Compare each placement's paid CPC with its affordable CPC per campaign.
- Propose step-capped placement adjustment changes and the off-Amazon setting per campaign.
- Hand over-target placements already at 0% to Step 3e, and budget-capped increases to Step 3d.

Carry its rows into Step 4. Do not change a campaign's placement adjustments and its keyword bids in the same cycle unless the rows say how one was recomputed for the other.

### Optional Step 3g: Audit Prompt Ads

Run or apply `amazon-prompt-ads-audit` when US spend rose with no setup change, the operator asks what AI shopping prompt ads cost, or prompts need a keep-or-pause decision.

Use it to:

- Reconcile the Prompts report with the campaign report and report prompt spend share per campaign.
- Keep, hold, or propose pausing each prompt on its own evidence.
- Hand campaigns whose non-prompt traffic is also above break-even to Step 3e and wasted-spend triage.

Carry its rows into Step 4. A prompt pause and a bid change on the same campaign in one cycle make the 7-day check hard to read; say which one the monitoring measures.

### Optional Step 3h: Review Delivery Promise

Run or apply `amazon-delivery-promise-bid-review` when the delivery promise changed (a stockout, a fulfilment switch, new regional stock), the operator wants to bid by delivery speed, or one region looks slow.

Use it to:

- Compare the promise for each advertised ASIN with the other organic top 10 results per keyword and ZIP code.
- Propose one capped test step only where the promise changed inside the ad window; leave stable promises to Step 3e.
- Turn a regional gap into an inventory question, with increases blocked while it is open.

Carry its rows into Step 4. Do not stack a delivery test step and a bid-check change on the same keyword in one cycle.

### Step 4: Orchestrate The Account

Run or apply `amazon-account-growth-operating-system`.

Classify every finding:

- `Protect`: risk to revenue, BSR, profit, or account stability.
- `Grow`: validated and retail-ready upside.
- `Fix Before Scaling`: upside exists but scale is blocked.
- `Monitor`: promising or concerning, but not action-ready.

Resolve conflicts:

- High-confidence protect findings override scale.
- Readiness blockers convert scale into fix-before-scale.
- Branded/defensive efficiency requires incrementality evidence before expansion.
- Low-confidence downside adds monitoring rather than blocking reversible high-confidence growth.
- Waste can fund growth only when isolated and not strategically protective.

### Optional Step 4b: Run Live Ads + Product-Intelligence Review

Run or apply `amazon-ads-live-review` when Live Ads MCP is available or when live Sponsored Products state may differ from static exports.

Use it to:

- Choose a review mode: `Live Optimization Review`, `Product-Aware Growth Review`, `Preflight / Approval Readiness Review`, or `Post-Change Readback / Monitoring Review`.
- Confirm the correct profile.
- Inspect current campaign budgets, states, bidding strategies, and placement modifiers.
- Map product ads to ASIN/SKU context.
- Check data freshness/quality and ASIN-level controls.
- Inspect product intelligence where available: category rank/BSR movement, BSR versus ads, price, estimated demand, rating/reviews, inventory or availability, Featured Offer / Buy Box, competitor signals, and seasonality.
- Detect budget changes.
- Detect keyword/target bid or state changes and negative changes when relevant.
- Detect live drift since optimization snapshots.
- Review previous snapshots, changelogs, entity history, pending evaluations, and cooldowns.
- Classify ASINs/campaigns/actions as `Grow`, `Fix Before Scaling`, `Protect`, `Monitor`, or `Blocked`.
- Convert the operating plan into exact action rows with entity IDs, current values, proposed values, preflight checks, approval status, readback checks, and monitoring windows.

Do not execute writes during this review. Treat it as the product-aware live-state bridge between analysis and approval.

### Step 5: Build The Action Queue

Every major action should include:

- Priority tier (P1, P2, P3).
- ASIN, campaign, keyword, search term, or target.
- Action type.
- Reason.
- Expected impact.
- Risk.
- Confidence.
- Timing.
- Whether human approval is required.

### Step 6: Monitor And Learn

For every major action define:

- Metrics to watch.
- Time window.
- Success condition.
- Failure condition.
- Next response.

Typical windows:

- 3 days: early spend, delivery, and obvious breakage.
- 7 days: early ACoS, CVR, orders, and BSR response.
- 14 days: performance validation and budget adjustment.
- 30 days: TACoS, BSR, organic sales, profitability, and strategic direction.

Run or apply `amazon-post-change-learning-review` at those checkpoints to score each change from exports: readback first, equal windows around the change day, outcomes only on settled data, overlapping changes read as a bundle, and keep, revert, extend, wait, or investigate rows. Feed its pending reverts, wait dates, and lessons into the next Step 4.

## Daily Short Workflow

Use the short workflow when the operator only needs a daily action plan:

1. Data coverage, quality, and freshness.
2. Top 3 protect risks.
3. Top 3 growth actions.
4. Top 3 fix-before-scale blockers.
5. Budget movement.
6. Approval required.
7. Monitoring triggers.

## Approval Rules

Require approval for:

- Large budget increases.
- Major bid increases.
- Pausing high-revenue or rank-defensive campaigns.
- Aggressive ranking campaigns.
- Structural campaign rebuilds.
- Actions on low-margin products.
- Actions during inventory or Featured Offer / Buy Box risk.
- Product-level strategy changes.
- Brand-defense reductions.
- Competitor attack expansion.
- Low-confidence recommendations.

For Live Ads MCP execution, every approved write also requires live preflight, exact entity IDs, current value, proposed value, expected impact, risk, readback, and monitoring criteria.
