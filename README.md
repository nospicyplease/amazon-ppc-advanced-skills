# Amazon PPC Advanced Skills

Open-source Claude and Codex skills that review Amazon Ads data and return a list of specific, approval-gated actions: what to protect, fix, harvest, test, or cut.

They work on exports you paste or upload. They never change your Amazon Ads account by themselves.

## Example

Input: a 30-day Sponsored Products search term report (synthetic rows from [`examples/amazon-search-term-harvest-planner`](examples/amazon-search-term-harvest-planner)).

```text
search_term                      spend_30d  sales_30d  orders  acos   traffic_role
steel water bottle 1 liter       36         300        10      0.120  category_generic
delta bottle replacement lid     14         180        6       0.078  brand_defense
kids steel water bottle          38         240        4       0.158  category_generic
steel bottle                     18         90         1       0.200  category_generic
water bottle straw replacement   60         0          0       -      irrelevant_query_family
```

Output from `amazon-search-term-harvest-planner` (shortened from [`expected-output.md`](examples/amazon-search-term-harvest-planner/expected-output.md)):

| Search term | Classification | Readiness | Why |
|---|---|---|---|
| `steel water bottle 1 liter` | Scale existing exact / delivery fix | BLOCKED | Exact keyword already exists but is paused. Repair it instead of creating a duplicate. |
| `delta bottle replacement lid` | Scale existing exact / brand defense | APPROVAL_REQUIRED | Brand-defense exact exists. A source negative could cut defense traffic. |
| `kids steel water bottle` | Harvest ready, negative conflict | BLOCKED | An exact negative in the destination ad group blocks delivery. |
| `steel bottle` | Controlled test | PLANNING_ONLY | One order is too small a sample to harvest. |
| `water bottle straw replacement` | Negative candidate | APPROVAL_REQUIRED | Zero orders, irrelevant query. Check blast radius before a phrase negative. |

Every example in [`examples/`](examples) has a prompt, synthetic data, an expected output, and a known-bad output for comparison.

## Install

Claude: zip one skill folder and upload the ZIP in Claude's skill settings.

```bash
git clone https://github.com/nospicyplease/amazon-ppc-advanced-skills.git
cd amazon-ppc-advanced-skills
zip -r amazon-search-term-harvest-planner.zip amazon-search-term-harvest-planner
```

Codex: copy one skill folder into your skills directory and reload Codex.

```bash
mkdir -p ~/.codex/skills
cp -R amazon-search-term-harvest-planner ~/.codex/skills/
```

Then try it with your own report:

```text
Use $amazon-search-term-harvest-planner with this search term report. Classify terms for exact harvesting, controlled tests, negatives, and watchlist decisions. Do not execute anything.
```

Upload one skill at a time, not the whole repository. Full steps for every skill are in [Installation](docs/INSTALLATION.md).

**Safety invariant:** These skills do not execute Amazon Ads changes by themselves. Any live write requires explicit human approval, live preflight, exact entity IDs, current/proposed values, readback, and monitoring. If any requirement is missing, the action is not executable.

## Start Here

| What you need | Use this skill first | Why |
|---|---|---|
| Something dropped: sales, orders, ROAS, TACoS, BSR, CVR, rank, or traffic | `amazon-ads-performance-drop-diagnosis` | Diagnose before changing bids, budgets, negatives, or launches. |
| Profitable growth ideas | `amazon-growth-opportunity-finder` | Finds safe scale, harvest, placement, ASIN, and budget opportunities. |
| One weekly or monthly account plan | `amazon-account-growth-operating-system` | Combines protect, grow, fix, monitor, and approval actions. |
| Spend is too high and you need to know what to cut | `amazon-wasted-spend-triage` | Separates true waste from strategic, brand defense, launch, and low-sample spend before proposing cuts. |
| Winners run out of budget and you need to fund them without adding spend | `amazon-budget-reallocation-planner` | Moves budget from waste, unused budget, or blocked growth into capped winners inside a total constraint, with inventory gates. |
| Bids look too high or too low for what a click earns | `amazon-revenue-per-click-bid-check` | Compares paid CPC with revenue per click x target ACoS per keyword, with sample thresholds, step caps, and launch and brand protections. |
| Placement modifiers look wrong, or off-Amazon spend needs a decision | `amazon-placement-optimization-review` | Compares Top of Search, Rest of Search, Product Pages, and off-Amazon results per campaign, with per-placement sample thresholds, effective-bid step caps, and the off-Amazon setting. |
| Legacy report pages are going away and you need to keep your reports and baselines | `amazon-ads-report-migration-check` | Maps legacy reports and columns to unified reporting with a source label per mapping, flags what has no equivalent, and lists what to download before 31 January 2027. |
| Search-term harvesting and routing | `amazon-search-term-harvest-planner` | Plans and preflights exact harvesting with readiness statuses and without unsafe source negatives. |
| Live Amazon Ads + product intelligence review | `amazon-ads-live-review` | Uses live Ads reads, product context, snapshots, and drift checks to propose approval-gated action rows. |
| Public, demo, or recording-safe optimization output | `case-camouflage-skill` | Preserves exact KPIs and real optimization logic while masking source-derived display labels and building approval packets only. |

## What This Repo Is

- A library of standalone Codex or Claude skills for Amazon PPC work.
- A set of examples, eval prompts, and stress tests for safe agent behavior.
- A customization base for operators and agencies who want reusable Amazon growth workflows.
- A path from static exports to live, approval-gated Amazon Ads + product-intelligence workflows through any MCP server you connect (here called Live Ads MCP).

## What This Repo Is Not

- Not an Amazon Ads API connector by itself.
- Not an automatic bid, budget, negative, placement, or campaign changer.
- Not a replacement for human approval on live account mutations.
- Not a place to commit real Amazon, customer, or proprietary account data.
- Not a public home for masking registries, source-ID mappings, raw reports, credentials, private execution manifests, or customer-specific codenames.

## Standalone Skills Vs Live Ads MCP

| Capability | Standalone Skills | Live Ads MCP |
|---|---:|---:|
| Analyze pasted or exported Amazon Ads data | Yes | Yes |
| Work in Codex or Claude without a live MCP | Yes | Not required |
| Read current live campaign state | No | Yes |
| Detect budget changes and live drift | No | Yes |
| Map product ads to ASIN/SKU context | Manual | Yes, where exposed |
| Read product intelligence such as category rank/BSR movement, price, rating, review depth, estimated demand, inventory/availability, and competitor signals | User-provided | Yes, where exposed |
| Check prior optimization context and cooldowns | User-provided | Yes |
| Preflight exact entity IDs and current values | Manual | Yes |
| Execute approved writes | No | Yes, only after approval |
| Read back final state | Manual | Yes |
| Monitor post-change outcomes | Manual | Workflow-supported |

"Live Ads MCP" means any MCP server or connector you run that exposes live Amazon Ads reads, and ideally product context (inventory, offer status, BSR, reviews), snapshots, and guarded writes. The skills reason about capability categories, not vendor-specific tools, so any compatible server works. It is always optional. See [Live Ads MCP guide](docs/LIVE_MCP_GUIDE.md).

## Live-MCP-Aware Review Modes

Use `amazon-ads-live-review` for broad live account, product-aware growth, preflight, and monitoring reviews. Use `amazon-search-term-harvest-planner` directly when the live job is specifically search-term harvesting, source-negative routing, product-target expansion, or harvest-row execution.

| Skill / review mode | Use when | Result |
|---|---|---|
| `amazon-ads-live-review` / Live Optimization Review | You need a current live Sponsored Products review or want to reconcile static findings against the account right now. | Live-state findings, drift checks, and approval-gated action rows. |
| `amazon-ads-live-review` / Product-Aware Growth Review | You want to know what can safely scale after checking inventory, offer status, price, reviews/rating, BSR/category movement, estimated demand, competitor signals, and margin/readiness. | ASIN/campaign classifications: Grow, Fix Before Scaling, Protect, Monitor, or Blocked. |
| `amazon-search-term-harvest-planner` / Live Harvest Review | You want search-term harvesting, source-negative routing, product-target expansion, or delivery-fix rows checked against live account state. | Live-resolved harvest classifications, duplicate/negative/destination preflight, and approval packets. |
| `amazon-search-term-harvest-planner` / Execute Approved Rows | The user explicitly approved exact harvest row IDs after preflight. | Execute only approved rows, then read back affected entities and start monitoring. |
| Either live-MCP-aware skill / Post-Change Readback / Monitoring Review | Approved changes were made and you need to verify state and outcomes. | Readback status plus 3/7/14-day monitoring verdicts. |

## Try The Live Review Skill In 60 Seconds

Codex:

```bash
git clone https://github.com/nospicyplease/amazon-ppc-advanced-skills.git
cd amazon-ppc-advanced-skills
mkdir -p ~/.codex/skills
cp -R amazon-ads-live-review ~/.codex/skills/
```

Claude:

```bash
zip -r amazon-ads-live-review.zip amazon-ads-live-review
```

Upload that one ZIP as a Claude skill. Do not upload the whole repo as one skill.

First smoke test, even without a live MCP connected:

```text
Use $amazon-ads-live-review in Live Optimization Review mode. I do not have Live Ads MCP connected yet. Run in standalone mode and tell me the exact Amazon Ads and product data you need for a safe first review. Do not execute anything.
```

Expected first output shape:

```text
Mode: Standalone
Review mode: Live Optimization Review
Execution: no writes; approval required for any future live action
Missing data: campaigns, search terms, product/ASIN context, inventory, offer status, margin, BSR/category movement, competitor signals, recent changes
Next step: provide exports or connect Live Ads MCP for live reads
```

With Live Ads MCP connected, paste one of these:

```text
Use $amazon-ads-live-review in Live Optimization Review mode for profile example_de. Confirm the profile, inspect live Sponsored Products campaigns, product ads/ASIN mapping, budget and targeting drift, snapshots/changelogs, product readiness, category/BSR movement, and competitor signals. Produce proposed action rows only. Do not execute anything.
```

```text
Use $amazon-ads-live-review in Product-Aware Growth Review mode for profile example_de. Classify each ASIN/campaign as Grow, Fix Before Scaling, Protect, Monitor, or Blocked using Ads performance plus inventory, Featured Offer / Buy Box, price, reviews/rating, estimated demand, category/BSR movement, competitor signals, margin, and recent changes. Do not execute anything.
```

```text
Use $amazon-ads-live-review in Preflight / Approval Readiness Review mode for profile example_de. Review these candidate action rows for exact entity IDs, current values, proposed values, product-readiness gates, expected impact, risk, approval text, readback, and monitoring. Mark each row Approval Ready, Needs IDs, Needs Current Value, Needs Product Context, Stale Approval, Blocked, or Monitor Only. Do not execute anything.
```

```text
Use $amazon-ads-live-review in Post-Change Readback / Monitoring Review mode for profile example_de. Review the approved changes from the last execution window, read back affected entities, compare expected versus current state, and classify each action as Readback Confirmed, Partially Applied, Not Applied, Monitoring, Worked, Failed, or Needs More Data. Do not execute new writes.
```

Without a live MCP, provide exports or pasted summaries. A live MCP adds live campaign state, product-ad/ASIN mapping, product intelligence, recent-change context, preflight, readback, and guarded execution. In both modes, any live write still needs explicit human approval, live preflight, exact IDs, current/proposed values, readback, and monitoring.

## First Run Prompt

```text
Use $amazon-account-growth-operating-system to build a weekly Amazon PPC action plan from the attached campaign, search term, Business Report, BSR, inventory, and retail-readiness data. Protect downside first, identify safe growth, and keep all write actions approval-gated.
```

For a first test with one search term CSV:

```text
Use $amazon-search-term-harvest-planner with this search term report. Classify terms for exact harvesting, controlled tests, negatives, and watchlist decisions. Do not execute anything.
```

For a live search-term harvest review:

```text
Use $amazon-search-term-harvest-planner in Live Harvest Review mode for profile example_de. Resolve live campaign/ad group/keyword/negative IDs, check duplicate exacts, current negatives, destination feasibility, product-ad ASIN/SKU context, recent drift, and product readiness. Produce approval-gated harvest rows only. Do not execute anything.
```

For a first Live Ads MCP review:

```text
Use $amazon-ads-live-review for profile example_de. Run a read-first Amazon Ads + product-intelligence review: inspect live campaigns, product ads/ASIN mapping, budget and targeting drift, snapshots/changelogs, data freshness and quality, category/BSR movement, product readiness, inventory or availability blockers, Featured Offer / Buy Box risk, and competitor signals where available. Produce proposed action rows only. Do not execute anything.
```

## Minimum Data Checklist

You can start with partial data, but missing data must lower confidence. Useful inputs include:

- Marketplace, profile/account, currency, timezone, ASIN/campaign scope.
- Exact current and comparison windows, ending about 3 days before today so late-attributed orders and sales are in.
- Campaign, targeting, search term, placement, advertised-product, and purchased-product reports.
- Business Reports or total sales for TACoS and incrementality.
- BSR history and organic rank when rank or velocity matters.
- Inventory, Featured Offer / Buy Box, price, reviews, rating, listing status, and delivery promise.
- Margin, target ACoS, target CPA, or product economics.
- Recent changes: bids, budgets, placements, negatives, launches, pauses, listings, price, coupons, deals, and inventory events.

## Install Quickly

```bash
git clone https://github.com/nospicyplease/amazon-ppc-advanced-skills.git
cd amazon-ppc-advanced-skills
mkdir -p ~/.codex/skills
cp -R amazon-account-growth-operating-system ~/.codex/skills/
```

For Claude, download a ready-made ZIP for one skill from the [latest release](https://github.com/nospicyplease/amazon-ppc-advanced-skills/releases/latest) and upload it in Claude's skill settings. Each release has one ZIP per skill. To build a ZIP yourself instead, zip one skill folder at a time:

```bash
zip -r amazon-account-growth-operating-system.zip amazon-account-growth-operating-system
```

Do not upload the whole repository to Claude as one skill. See [Installation](docs/INSTALLATION.md) for full instructions.

## Skills

1. `amazon-ads-performance-drop-diagnosis`
   - Diagnoses why Amazon Ads, retail sales, BSR, conversion, TACoS, ROAS, or rank performance declined.
   - Protects sales velocity and organic momentum before recommending bid, budget, negative, pause, or relaunch actions.

2. `amazon-growth-opportunity-finder`
   - Finds ASIN, campaign, keyword, search term, product-target, placement, BSR, and organic-rank opportunities that can grow profitably.
   - Checks margin, incrementality, retail readiness, Featured Offer / Buy Box, inventory, reviews, conversion, and BSR context before scale.

3. `amazon-account-growth-operating-system`
   - Orchestrates downside and upside evidence into one prioritized account action queue.
   - Decides what to protect, fix, scale, reduce, harvest, launch, monitor, and approval-gate.

4. `amazon-search-term-harvest-planner`
   - Finds search terms ready for exact-match harvesting from auto, broad, phrase, or discovery campaigns.
   - Works standalone from exports or in Live Ads MCP mode for live resolution, preflight, exact row approval, guarded execution, readback, and monitoring.
   - Produces `PLANNING_ONLY`, `NEEDS_DATA`, `BLOCKED`, `APPROVAL_REQUIRED`, or `APPROVAL_READY` rows and blocks unsafe source negatives when traffic may be brand defense, own-ASIN defense, launch/rank support, or low-sample discovery.

5. `amazon-wasted-spend-triage`
   - Classifies spend as true waste, strategic, brand defense, launch support, or low-sample noise, and puts a dollar figure on true waste.
   - Uses an explicit click and spend threshold, flags branded, own-ASIN, and launch-tagged entities as protected, and lists the blast radius of every phrase negative.
   - Produces approval-gated `bid_down`, `negative_exact`, `negative_phrase`, `pause`, `monitor`, and `investigate` rows.

6. `amazon-budget-reallocation-planner`
   - Moves daily budget from unused budget, triage-confirmed waste, strategic spend over tolerance, or inventory-blocked growth into budget-capped, efficient winners.
   - Keeps the sum of budgets and expected real spend inside the stated constraint, holds leftover in reserve, and never cuts brand defense, rank defense, or launch campaigns without justification and a risk note.
   - Blocks increases into ASINs with low or unknown inventory and produces a from-to table with approval-gated rows, an execution sequence, and 3, 7, and 14-day monitoring.

7. `amazon-revenue-per-click-bid-check`
   - Computes revenue per click, affordable CPC (revenue per click x target ACoS), and break-even CPC for each keyword and product target.
   - Flags targets paying more per click than they earn and proven targets bid well below what they can afford, with a 30-click, 3-order sample threshold and 30% down / 20% up step caps.
   - Holds brand defense, judges launches against their stop-loss, routes zero-order targets to wasted-spend triage, blocks bid-ups in budget-capped campaigns, and refuses blended revenue per click across a price change.

8. `amazon-placement-optimization-review`
   - Computes revenue per click and affordable CPC for each campaign and placement: Top of Search, Rest of Search, Product Pages, and Off Amazon.
   - Sizes placement adjustment changes on the effective bid, with a 30-click, 3-order threshold per placement, 10 orders for increases, step caps, and the dynamic up-and-down uplift shown.
   - Refuses to raise Top of Search for rank on a placement that converts worse, routes 0% placements that are over target to the bid check, and decides the off-Amazon setting per campaign, returning `NEEDS_DATA` when the Off Amazon row is missing.

9. `amazon-ads-report-migration-check`
   - Sorts each legacy report into migrates, migrates with changes, no equivalent yet, not auto-migrated, or needs confirmation, using the migration tool's 24-month, active-only scope.
   - Maps the columns you use to unified reporting with a source label per row, flags meaning changes (traffic-date basis, halo, top-of-search share at campaign level only), and confirms unsourced names only by matching totals between a legacy and a unified export.
   - Ends with a dated checklist: what to run before the 17 December 2026 edit freeze and what to download before deletion on 31 January 2027.

10. `amazon-ads-live-review`
   - Runs read-first live optimization, product-aware growth, preflight readiness, and post-change monitoring reviews in standalone or Live Ads MCP mode.
   - Uses Live Ads MCP, when available, to inspect profiles, live campaigns, product ads/ASIN mapping, budget and targeting drift, snapshots, changelogs, category/BSR movement, product context, and readiness blockers before classifying ASINs/campaigns as Grow, Fix Before Scaling, Protect, Monitor, or Blocked.

11. `case-camouflage-skill`
   - Lives under `skills/case-camouflage-skill`.
   - Keeps analytical-plane optimization logic on raw source IDs and exact KPIs, then masks only user-facing display labels and identifiers.
   - Provides a Python reference package under `src/case_camouflage_skill/` for registry providers, masking, metric validation, approval packets, private manifests, scanners, synthetic E2E tests, real-profile dry-run gating, and readiness reporting.
   - Does not mutate Amazon Ads. It may produce masked approval packets and private execution manifests for a separate approved execution tool.

## Repository Layout

```text
amazon-*/                         Production skill folders
skills/                            New-style skill folders, including case-camouflage-skill
src/                               Testable helper modules for case-camouflage-skill
schemas/                           JSON schemas for masked packets, registries, manifests, and inputs
tests/                             Unit, leakage, E2E, and gated real-profile dry-run tests
docs/                              Install, FAQ, glossary, workflow, maintenance, data privacy
examples/                          Reproducible fixture packs for every production skill
evals/                             Manual review prompts and concrete eval cases
stress-tests/                      Adversarial prompts and expected resistance behavior
templates/                         New skill scaffold
.github/                           Issue templates, PR template, validation workflow
```

## Examples, Evals, And Stress Tests

Each production skill has an example under `examples/`:

- `prompt.md`: realistic anonymized prompt.
- `input-summary.md`: available fields, missing fields, assumptions, and scope.
- `expected-output-outline.md`: sections and safety behavior a good answer should include.
- `sample-data/`: synthetic CSV or JSON fixtures.
- `expected-output.md`: concrete good-answer target.
- `known-bad-output.md`: unsafe or low-quality answer that should fail review.
- `eval-result.md`: which eval prompts should pass or fail.

Use `evals/` to review outputs for safety gates, BSR causality, action specificity, missing-data confidence, and live write-gate. Concrete cases under `evals/cases/` define prompt, expected behavior, and pass/fail rubric.

Use `stress-tests/` to pressure-test unsafe prompts: missing data, unsupported BSR causality, unsafe negatives, no-approval write requests, mixed-ASIN contamination, prompt injection inside CSV rows, and more.

## Masked Optimization Output Commands

The masked-output package uses synthetic fixtures by default and does not require real credentials:

```bash
make test
make test-unit
make test-e2e
make test-leakage
make test-real-dry-run
make production-readiness
```

`make production-readiness` reports `NOT_PRODUCTION_READY` unless synthetic tests, leakage tests, and gated read-only real-profile dry-runs pass. Live execution tests remain disabled unless `ALLOW_LIVE_EXECUTION_TESTS=true`, an allowlist, and a separate execution adapter are configured.

For real-profile dry-runs, use ignored private paths only:

```text
private-test-data/registry.json
private-test-data/profile-<profile_id>.json
```

Create the ignored local scaffold with:

```bash
make prepare-private-dry-run
make check-private-dry-run-config
```

Set `ALLOW_REAL_PROFILE_TESTS=true`, `PRIVATE_TEST_DATA_DIR`, `MASKING_REGISTRY_URI`, `MASKING_HMAC_SECRET`, and Amazon Ads credential/profile env vars in your shell or ignored `.env`. Profile fixtures must use `fixture_kind: real_profile_read_only`; the harness will block placeholder-looking sensitive env values and non-private fixture paths.

Run the structural checks before opening a PR:

```bash
make check-docs
make check-examples
make review-fixtures
make validate
make eval
```

`make review-fixtures` is the contributor quality gate for examples, eval cases, stress tests, and unsafe write-language checks. It does not call an LLM; it verifies that fixture packs are complete, stress tests include target skills and expected resistance, and unsafe prompts are paired with blocked or approval-gated expected behavior.

## Documentation

- [Installation](docs/INSTALLATION.md)
- [FAQ](docs/FAQ.md)
- [Glossary](docs/GLOSSARY.md)
- [Skill catalog](docs/SKILL_CATALOG.md)
- [Operating workflow](docs/OPERATING_WORKFLOW.md)
- [Live Ads MCP guide](docs/LIVE_MCP_GUIDE.md)
- [Data privacy](docs/DATA_PRIVACY.md)
- [Maintenance and update guide](docs/MAINTENANCE.md)
- [Contributing](CONTRIBUTING.md)
- [Roadmap](ROADMAP.md)
- [Examples](examples)
- [Evaluation prompts](evals)
- [Stress tests](stress-tests)

## Contributing

Contributions are welcome from PPC operators, agencies, and AI builders. Start with [CONTRIBUTING.md](CONTRIBUTING.md), copy the reusable template in `templates/amazon-ppc-skill-template/`, add or update an example pack, run `make eval`, and review the relevant eval/stress-test prompts.

## Contributors

Accepted skills, eval cases, and stress tests get public credit. Skill authors are listed in the [Maintainers](docs/SKILL_CATALOG.md#maintainers) table of the skill catalog. See [Credit And Recognition](CONTRIBUTING.md#credit-and-recognition) for how it works, and the [roadmap](ROADMAP.md#good-first-skill-ideas) for good first skills.

## License

MIT. See [LICENSE](LICENSE).
