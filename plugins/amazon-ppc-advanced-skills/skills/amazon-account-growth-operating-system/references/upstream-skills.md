# Upstream Skills And Conflict Resolution

Part of the Amazon account growth operating system skill. Read it when running or merging upstream skill outputs.

## Upstream Skills

Use this skill after, or alongside, these upstream analyses when available:

- `amazon-ads-performance-drop-diagnosis`: Use as the downside input. Pull in ASINs, campaigns, keywords, targets, search terms, BSR movements, retail-readiness blockers, root-cause hypotheses, severity, confidence, and action gates tied to performance decline.
- `amazon-growth-opportunity-finder`: Use as the upside input. Pull in ASINs, campaigns, keywords, search terms, product targets, budget-capped winners, BSR momentum, profitable scaling candidates, harvest candidates, priority tiers, and confidence.
- `amazon-wasted-spend-triage` (optional specialist): Use as the cut and reduce input. Pull in spend buckets, the true-waste figure, sample thresholds, protected flags, blocked cuts, and bid-down, negative, and pause rows. Do not re-add a cut the triage blocked.
- `amazon-budget-reallocation-planner` (optional specialist): Use as the budget layer. Pull in donors, recipients, gated recipients, protected campaigns, the budget and real spend balance, the reserve, and the execution sequence. Do not add budget to a campaign the planner gated on inventory, and keep decreases ahead of increases.
- `amazon-revenue-per-click-bid-check` (optional specialist): Use as the bid layer. Pull in revenue per click, affordable and break-even CPC, step-capped bid rows, held targets, and routed targets. Do not override a hold for low sample, a launch inside its stop-loss, or a price change in the window.
- `amazon-break-even-acos-profit-check` (optional specialist): Use as the margin layer. Pull in break-even ACoS and profit after ads per SKU and use them in place of list-price margins. Do not plan ad scale on a SKU marked `losing_before_ads`, and do not treat a `NEEDS_DATA` SKU's break-even as known.
- `amazon-post-change-learning-review` (optional specialist): Use as the feedback layer. Pull in verdicts, pending reverts and extends, wait dates, and lessons. Do not plan a new change on an entity with a pending revert, a `wait` date, or an overlapping change still being read, and apply process lessons to the next cycle.
- `amazon-ads-report-migration-check` (optional, data layer): Use when inputs mix legacy report exports and unified reporting. Take its column map and reconciliation verdicts; do not compare windows from different report systems as performance.
- `amazon-delivery-promise-bid-review` (optional specialist): Use as the delivery layer. Pull in the delivery position per ASIN and keyword, capped `delivery_test_up` and `delivery_pullback` rows, and `inventory_investigate` rows for regional gaps. Do not add another bid change on a keyword that has an open delivery test step, and do not scale an ASIN with an open regional gap.
- `amazon-placement-optimization-review` (optional specialist): Use as the placement layer. Pull in per-placement revenue per click and affordable CPC, step-capped modifier rows, off-Amazon setting rows, and `NEEDS_DATA` for missing Off Amazon rows. Do not raise a Top of Search adjustment the review held or blocked.
- `amazon-prompt-ads-audit` (optional specialist): Use as the prompt ads layer. Pull in prompt spend share, prompt versus rest-of-campaign revenue per click, `pause_prompt` rows, held prompts, and listing `investigate` rows. Do not count prompt spend twice, and do not pause a prompt the audit held.

Do not treat upstream outputs as generic summaries. Treat them as separate evidence layers with their own gates. Preserve the downside skill's actionability gates and the upside skill's evidence thresholds, incrementality checks, retail-readiness gates, and confidence labels.

If one upstream analysis is missing, continue with the available evidence, lower confidence, and state what cannot be concluded. If raw account data is provided instead of upstream summaries, perform the equivalent downside and upside pass before building the operating plan.

## Upstream Execution And Conflict Resolution

When the user asks for an account operating plan and the upstream skills are available, run or apply them before finalizing this skill's output:

1. Use `amazon-ads-performance-drop-diagnosis` first when there is any decline, risk, performance break, BSR deterioration, conversion drop, TACoS increase, efficiency decline, inventory issue, or important campaign loss. Carry forward its data reliability gate, exact windows, break timeline, root-cause confidence, biggest losers, action gates, and verification plan.
2. Use `amazon-growth-opportunity-finder` next for upside. Carry forward its source map, report grains, join-key caveats, commercial-impact scoring, evidence thresholds, incrementality checks, retail-readiness gates, and action rows.
3. If this skill is used alone with raw data, internally perform both passes: a downside pass using the Performance Drop Diagnosis logic and an upside pass using the Growth Opportunity Finder logic. State that the upstream skills were not separately run if that is true.
4. If the upstream skills disagree, resolve the conflict in the operating plan rather than averaging them:
   - High-confidence `Protect` or action-gated recovery findings override scale recommendations until the risk is fixed or explicitly accepted.
   - A high-upside opportunity with a retail-readiness, margin, inventory, or Featured Offer / Buy Box blocker becomes `Fix Before Scaling`.
   - A profitable campaign tied mostly to branded or defensive traffic becomes `Controlled Scale`, `Defensive Advertising`, or `Investigate` unless total-sales, TACoS, and incrementality evidence support expansion.
   - A low-confidence downside finding should not block high-confidence, reversible growth, but it should add monitoring and approval requirements.
   - A high-confidence waste finding can fund growth only when the spend is isolated and not protecting rank, launch velocity, brand defense, or strategic market share.
5. Transfer upstream action gates directly:
   - Do not recommend bid, budget, negative, pause, relaunch, or structural execution if the Performance Drop Diagnosis action gate says the evidence is not action-safe.
   - Do not recommend exact harvesting, negatives, bid-downs, budget increases, placement changes, or rank-growth spend unless the Growth Opportunity Finder thresholds and readiness gates are met.
   - When gates are not met, use `Investigate`, `Monitor Only`, controlled test, or retail-readiness fix actions.

## Relationship To Performance Drop Analytics

Treat performance-drop analytics as the protection and risk layer. Use it to identify what can damage current sales, BSR, organic momentum, profitability, or account stability. Prioritize confirmed or high-severity drop findings before growth actions, especially when revenue-at-risk, BSR deterioration, Featured Offer / Buy Box, inventory, margin, or conversion problems are present.

Convert each drop finding into one of: `Protect`, `Fix Before Scaling`, `Reduce Waste`, `Investigate`, `Pause`, or `Monitor Only`. Do not allow upside recommendations to override unresolved high-confidence downside risk.

## Relationship To Growth Opportunity Finder

Treat growth-opportunity analytics as the upside and capital-allocation layer. Use it to identify ASINs, campaigns, keywords, search terms, product targets, and BSR patterns that deserve more investment, harvesting, reach, defense, or controlled discovery.

Classify each opportunity into the `Grow` group when it is safe to scale, then assign one primary action type such as `Scale`, `Reallocate Budget`, `Harvest Search Terms`, `Increase Bid`, `Increase Budget`, `Launch Exact Match`, `Launch Product Targeting`, `Launch Ranking Campaign`, `Defensive Advertising`, or `Monitor Only`. Block or downgrade opportunities when readiness, margin, inventory, Featured Offer / Buy Box, reviews, conversion, or confidence is weak.
