# Roadmap

This roadmap is intentionally practical: every item should help an Amazon operator, agency, or AI builder turn messy account data into safer decisions.

## Project Direction

Amazon PPC Advanced Skills should become an open-source library of expert agent workflows for:

- Diagnosing performance drops and account risks.
- Finding profitable growth opportunities.
- Turning findings into approval-ready action queues.
- Teaching safe live-operation patterns for Live Ads MCP and other execution layers.

The skills must remain useful with static exports in Codex or Claude. Live Ads MCP should be additive: live Amazon Ads reads, product intelligence, recent-change context, preflight checks, snapshots, guarded execution, and readback.

## Near-Term Priorities

1. Contributor foundation: templates, issue templates, roadmap, and clearer install docs.
2. Harden the live review skill with anonymized examples and evaluation prompts.
3. Add sample prompts and expected outputs for each existing skill.
4. Add more specialist PPC skills that plug into the existing operating system.
5. Add validation and evaluation examples that show what good outputs look like.

## Current Maturity

| Skill | Status | Main Gap Before v1 |
|---|---|---|
| `amazon-ads-performance-drop-diagnosis` | Production-oriented draft | More sample data fixtures and known-bad outputs. |
| `amazon-growth-opportunity-finder` | Production-oriented draft | Clearer thresholds for scale vs watchlist decisions by data volume. |
| `amazon-account-growth-operating-system` | Orchestrator draft | More examples showing conflict resolution across upstream findings. |
| `amazon-search-term-harvest-planner` | Good-first-skill complete | Fixture coverage for duplicate exact keywords and source-negative blockers. |
| `amazon-wasted-spend-triage` | Good-first-skill complete | Sponsored Brands and Sponsored Display examples; an example with missing protection lists. |
| `amazon-budget-reallocation-planner` | Good-first-skill complete | Portfolio-level budget caps, Sponsored Brands and Sponsored Display budgets, and an example with missing out-of-budget data. |
| `amazon-revenue-per-click-bid-check` | Good-first-skill complete | Sponsored Brands and Sponsored Display bids, product-target examples, and an example with missing margin. |
| `amazon-placement-optimization-review` | Good-first-skill complete | Sponsored Brands placements, an Amazon Business placement example, and a refresh once Amazon documents the off-Amazon report labels. |
| `amazon-prompt-ads-audit` | Good-first-skill complete | A real anonymized Prompts report, a refresh if Amazon adds a campaign-level prompt setting or moves the report into unified reporting, and other marketplaces when prompts launch there. |
| `amazon-post-change-learning-review` | Good-first-skill complete | Sponsored Brands and Sponsored Display examples with 14-day attribution, an example with no current-value export, and a partially applied multi-entity change. |
| `amazon-break-even-acos-profit-check` | Good-first-skill complete | A real anonymized settlement, an EU example with VAT, merchant-fulfilled shipping, and Date Range report input. |
| `amazon-ads-report-migration-check` | Good-first-skill complete | Refresh when Amazon changes the timeline or publishes the full field list; confirm spend and units names from a real unified export; DSP example. |
| `amazon-delivery-promise-bid-review` | Good-first-skill complete | A real anonymized promise history, an example with time-of-day cutoff checks, weighting ZIP codes by order share, and other marketplaces. |
| `amazon-ads-live-review` | Product-aware live review skill draft | More full-cycle examples for preflight/readback outcomes and broader Sponsored Brands/Sponsored Display boundaries. |

## Needed Before v1

- Add sample CSV/JSON fixtures for each production skill.
- Add one full `expected-output.md` and one `known-bad-output.md` per production skill.
- Turn the strongest stress tests into repeatable eval cases with pass/fail criteria.
- Add link checks and frontmatter checks to CI.
- Extract common Amazon PPC guardrails into shared references when duplication becomes hard to maintain.
- Confirm the license, security, and data privacy docs are visible in the README and PR template.

## Contributor Priority Levels

- `P0 safety`: approval gates, live write blockers, BSR causality, data privacy, prompt injection, and missing-data confidence.
- `P1 onboarding`: README clarity, install friction, glossary, FAQ, examples, and first-run prompts.
- `P2 skill coverage`: narrow Amazon PPC workflows that plug into the operating system.
- `P3 polish`: formatting, wording, taxonomy cleanup, and non-blocking reference improvements.

## Good First Skill Ideas

These are scoped so a PPC operator can contribute one workflow without needing to redesign the whole project.

Completed:

- `amazon-search-term-harvest-planner`: exact-match harvesting, safe source-negative routing, duplicate checks, and watchlist decisions.
- `amazon-wasted-spend-triage`: separates true waste from strategic, brand defense, launch, and low-sample spend, with sample thresholds, protected flags, and phrase-negative blast radius.
- `amazon-budget-reallocation-planner`: moves budget from waste, unused budget, or blocked growth into capped winners inside a total constraint, with protected campaigns, inventory gates, and 3/7/14-day monitoring.
- `amazon-revenue-per-click-bid-check`: compares paid CPC with revenue per click x target ACoS, with sample thresholds, step caps, launch stop-loss, price-change and budget-cap gates.
- `amazon-post-change-learning-review`: readback, equal windows around the change day, 3/7/14-day checks on settled data, noise bands, overlap detection, and keep, revert, or extend rows with lessons.
- `amazon-placement-optimization-review`: per-placement revenue per click and affordable CPC, effective-bid step caps, bidding-strategy uplift, no Top of Search rank chasing on weak placements, and the off-Amazon setting per campaign.
- `amazon-prompt-ads-audit`: prompt spend share and prompt versus rest-of-campaign revenue per click from the Prompts report, one decision per prompt with zero-order and break-even gates, and no invented opt-out or prompt bid.
- `amazon-break-even-acos-profit-check`: break-even ACoS and profit after ads per SKU from the settlement report, ad spend, and the seller's costs, with refunds, coupons, and unsplit ad spend handled, and losses split into ads versus unit economics.
- `amazon-ads-report-migration-check`: legacy report inventory by migration outcome, sourced column map with value-based confirmation, and a dated export checklist before the 31 January 2027 deletion.
- `amazon-delivery-promise-bid-review`: delivery promise against the organic top 10 per keyword and ZIP code from any data source, stable versus recently changed promises, capped test steps, regional gaps as inventory questions, and no invented delivery or location targeting.

Next good first skills:

1. `amazon-inventory-aware-ppc-scaling`
   - Blocks or throttles scale when days of supply, inbound stock, or Featured Offer / Buy Box risk makes growth unsafe.
   - Useful for brands that over-advertise into stockouts.

2. `amazon-bsr-rank-rescue`
   - Diagnoses BSR or organic-rank deterioration and builds a recovery plan.
   - Must distinguish PPC traffic loss, conversion loss, retail readiness, competitor moves, and category demand.

3. `amazon-brand-defense-audit`
   - Reviews branded and own-ASIN defensive coverage.
   - Must check incrementality before recommending expansion or reduction.

4. `amazon-product-target-expansion`
   - Mines converting product targets and purchased ASIN patterns.
   - Should separate competitor conquesting, own-ASIN defense, category adjacency, and irrelevant targets.

5. `amazon-launch-readiness-ppc-plan`
   - Builds a controlled launch plan from margin, stock, listing readiness, review position, target keywords, and budget.
   - Must include monitoring and stop-loss criteria.

## Advanced Skill Ideas

- Sponsored Brands growth and new-to-brand analysis.
- Sponsored Display remarketing and product targeting review.
- Marketplace expansion plan by country.
- Category competitor movement monitor.
- Variation-level traffic and conversion diagnosis.
- Listing-before-spend audit using sessions, CVR, reviews, rating, price, and content signals.
- Agency account review pack that prepares a client-facing weekly summary.

## Live Ads MCP Direction

The main bridge skill is `amazon-ads-live-review`. It should stay the single entry point for live Sponsored Products optimization review, product-aware growth review, preflight readiness, and post-change readback/monitoring. Future live-MCP-specific skills should be justified only when they cover a distinct workflow that would make this bridge too broad.

Live-MCP-aware workflows should follow the same read-first pattern:

1. Read live Ads state and historical analytics.
2. Join product intelligence: ASIN/SKU context, inventory, Featured Offer / Buy Box, category rank/BSR movement, price, reviews/rating, competitor signals, and product readiness where available.
3. Detect changes, risks, and opportunities.
4. Propose exact action rows.
5. Run preflight checks before any write.
6. Require explicit approval for all material changes.
7. Execute only the approved changes.
8. Read back the resulting state and define monitoring windows.

Open-source skills should describe the workflow even when Live Ads MCP is unavailable.

## Live Workflow Principles

- Let operators get value from static exports before they connect any live tooling.
- Keep trust high by making no-write-by-default behavior obvious in README, examples, evals, and live-MCP-specific skills.
- Keep action rows tool-neutral so they work with any MCP server or execution layer that supports preflight and readback.
- Turn repeated contributor ideas into live-MCP-aware workflows only when live state materially improves safety or execution quality.

## Success Signals

- Operators can install the repo and run a useful review in under 10 minutes.
- Contributors can add a new skill without asking how the repo is structured.
- Skills produce action-ready recommendations without pretending uncertain data is certain.
- Operators can move from static skill outputs to live, approval-gated execution with the MCP tooling they already use.
