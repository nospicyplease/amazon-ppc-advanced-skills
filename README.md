# Amazon PPC Advanced Skills

Open-source Claude and Codex skills for Amazon Ads PPC. Give one a report and get a list of exact changes: what to cut, fund, harvest, or leave alone.

They work from exported reports, or live through an Amazon Ads MCP server. Nothing changes in your account without your approval.

Made by [Rocketcart](https://www.rocketcart.io). Don't want to export reports? Our [free audit](https://www.rocketcart.io/pages/audit?utm_source=github&utm_medium=readme) reads your Amazon Ads account and shows what is wrong, product by product.

## Try It In Two Minutes

1. Download one skill, for example [`amazon-search-term-harvest-planner.zip`](https://github.com/nospicyplease/amazon-ppc-advanced-skills/releases/latest/download/amazon-search-term-harvest-planner.zip). Every skill has its own ZIP on the [latest release](https://github.com/nospicyplease/amazon-ppc-advanced-skills/releases/latest).
2. In Claude, open [Customize > Skills](https://claude.ai/customize/skills), click **+**, then **Create skill** > **Upload a skill**, and pick the ZIP. Code execution must be on in Settings > Capabilities. For Codex, unzip it into `~/.codex/skills/` and reload.
3. Start a chat, attach your 30-day Sponsored Products search term report, and paste:

```text
Use $amazon-search-term-harvest-planner with this search term report. Classify terms for exact harvesting, controlled tests, negatives, and watchlist decisions. Do not execute anything.
```

No report at hand? Attach [`search-term-report.csv`](examples/amazon-search-term-harvest-planner/sample-data/search-term-report.csv) and [`existing-keywords-negatives.csv`](examples/amazon-search-term-harvest-planner/sample-data/existing-keywords-negatives.csv) from the synthetic example and compare your result with the one below.

Legacy Sponsored ads report pages stop taking new reports and edits on 17 Dec 2026. To see which of your reports move to unified reporting and what to download first, use [`amazon-ads-report-migration-check.zip`](https://github.com/nospicyplease/amazon-ppc-advanced-skills/releases/latest/download/amazon-ads-report-migration-check.zip) the same way.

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
| `steel bottle` | Watchlist | PLANNING_ONLY | One order. A controlled test needs 3. |
| `water bottle straw replacement` | Negative candidate | APPROVAL_REQUIRED | Zero orders, irrelevant query. Check blast radius before a phrase negative. |

Every example in [`examples/`](examples) has a prompt, synthetic data, an expected output, and a known-bad output for comparison.

## Install All Skills At Once

Claude Code (5 core skills; the rest install from this repo):

```text
/plugin install rocketcart-ppc-skills --marketplace nospicyplease/amazon-ppc-advanced-skills
```

Claude Code, Codex, Cursor, and other agents that read skill folders, with the open [`skills`](https://skills.sh) installer:

```bash
npx skills add nospicyplease/amazon-ppc-advanced-skills
```

## Install From Source

Claude: zip one skill folder and upload it as in step 2 above.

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

Upload one skill at a time, not the whole repository. Full steps for every skill are in [Installation](docs/INSTALLATION.md).

**What can change your account:** Only `amazon-search-term-harvest-planner` can apply changes, only the rows you approve by row ID, and only through an Amazon Ads MCP server you connect. It checks current values first and reads the result back. Every other skill only proposes changes.

## Start Here

| What you need | Use this skill first | Why |
|---|---|---|
| Something dropped: sales, orders, ROAS, TACoS, BSR, CVR, rank, or traffic | `amazon-ads-performance-drop-diagnosis` | Finds what broke and when, before you touch bids or budgets. |
| Profitable growth ideas | `amazon-growth-opportunity-finder` | Finds what can scale profitably, and what must be fixed first. |
| One weekly or monthly account plan | `amazon-account-growth-operating-system` | One ranked action list: protect, fix, grow, monitor. |
| You want to know your real break-even ACoS and which products lose money after ads | `amazon-break-even-acos-profit-check` | Break-even ACoS per SKU from your settlement report, ad spend, and your own costs. Counts refunds, coupons, and fees. Says whether a loss comes from ads or from the product. |
| Spend is too high and you need to know what to cut | `amazon-wasted-spend-triage` | Puts a dollar figure on true waste. Brand, launch, and low-sample spend are not waste. |
| Winners run out of budget and you need to fund them without adding spend | `amazon-budget-reallocation-planner` | Moves budget from waste into winners that run out of budget. The total stays inside your limit. No money into low stock. |
| Bids look too high or too low for what a click earns | `amazon-revenue-per-click-bid-check` | Affordable CPC = revenue per click x target ACoS. Flags bids above it and proven targets far below it. No change under 30 clicks and 3 orders. |
| Placement modifiers look wrong, or off-Amazon spend needs a decision | `amazon-placement-optimization-review` | The same math per placement: Top of Search, Rest of Search, Product Pages, and off-Amazon. |
| Delivery got faster or slower and you want to know if bids should follow | `amazon-delivery-promise-bid-review` | Compares your delivery promise with the top 10 on the same search, per ZIP code. One small bid step only when the promise changed recently. A slow region is an inventory fix, not a bid. |
| AI prompt ads are charging clicks and you want to know if they pay | `amazon-prompt-ads-audit` | What prompt clicks cost and earn next to the rest of the campaign. Pauses only the prompts that lose money. |
| You made changes and want to know whether they worked | `amazon-post-change-learning-review` | Checks each change landed, then compares 14 days before and after. No verdict before orders settle or under 30 clicks and 3 orders. |
| Legacy report pages are going away and you need to keep your reports and baselines | `amazon-ads-report-migration-check` | Says which old reports move to unified reporting, what each column is called now, and what to download before 31 January 2027. |
| Search-term harvesting and routing | `amazon-search-term-harvest-planner` | Picks search terms ready for exact match. Does not add negatives that cut good traffic. |
| Live Amazon Ads + product intelligence review | `amazon-ads-live-review` | Reads the live account through an MCP server and checks product context before proposing changes. |
| Public, demo, or recording-safe optimization output | `case-camouflage-skill` | Hides real brand, product, and campaign names and keeps the numbers exact, so results are safe to share. Never applies changes. |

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
| Apply approved changes | No | Harvest planner only, for rows you approve by ID |
| Read back final state | Manual | Yes |
| Monitor post-change outcomes | From exports, with `amazon-post-change-learning-review` | Workflow-supported |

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
   - Finds why sales, ROAS, TACoS, BSR, conversion, or rank dropped, and when.
   - No bid, budget, negative, or pause advice until the data supports a cause.

2. `amazon-growth-opportunity-finder`
   - Finds ASINs, campaigns, keywords, search terms, and placements that can scale profitably.
   - Checks margin, inventory, Featured Offer / Buy Box, reviews, and conversion first. Low ACoS alone is not a reason to scale.

3. `amazon-account-growth-operating-system`
   - Combines drop and growth findings into one ranked action list.
   - When findings conflict, it protects existing sales first.

4. `amazon-search-term-harvest-planner`
   - Finds search terms ready for exact match in auto, broad, phrase, and discovery campaigns.
   - Every row gets a status: `PLANNING_ONLY`, `NEEDS_DATA`, `BLOCKED`, `APPROVAL_REQUIRED`, or `APPROVAL_READY`.
   - Blocks source negatives on brand defense, own-ASIN, launch, and low-sample traffic.
   - With a Live Ads MCP it can apply the rows you approved, then read them back.

5. `amazon-wasted-spend-triage`
   - Sorts spend into true waste, strategic, brand defense, launch support, and low-sample noise. Puts a dollar figure on true waste.
   - Nothing is waste below an explicit click and spend threshold. Every phrase negative lists what else it would block.
   - Outputs `bid_down`, `negative_exact`, `negative_phrase`, `pause`, `monitor`, and `investigate` rows for you to approve.

6. `amazon-budget-reallocation-planner`
   - Moves daily budget from unused budget and confirmed waste into efficient campaigns that run out of budget.
   - The total stays inside your limit. No step above 30%. Leftover is held in reserve.
   - No increase into ASINs with low or unknown inventory. Brand defense, rank defense, and launch campaigns are not cut without a stated reason.

7. `amazon-revenue-per-click-bid-check`
   - Affordable CPC = revenue per click x target ACoS. Computed per keyword and product target, with break-even CPC.
   - Flags targets that pay more per click than they earn, and proven targets bid far below what they can afford.
   - No change under 30 clicks and 3 orders. Steps are capped at 30% down and 20% up. Zero-order targets go to wasted-spend triage.

8. `amazon-placement-optimization-review`
   - The same revenue-per-click math for each placement: Top of Search, Rest of Search, Product Pages, and Off Amazon.
   - No change under 30 clicks and 3 orders per placement. Increases need 10 orders. Steps are capped on the effective bid.
   - Does not raise Top of Search on a placement that converts worse. A missing Off Amazon row is `NEEDS_DATA`, not zero.

9. `amazon-prompt-ads-audit`
   - Shows what AI prompt clicks cost and earn, next to the rest of the same campaign. Prompt spend is already inside campaign spend, so it is never added on top.
   - Pauses a prompt only with no orders past the click and spend gates, or 3+ orders above break-even ACoS. 1-2 orders: hold.
   - Amazon has no campaign-level off switch and no prompt bid. A missing Prompts report is `NEEDS_DATA`, not an estimate.

10. `amazon-post-change-learning-review`
   - Checks that each change landed, then compares equal windows before and after it: delivery at 3 days, CPC at 7, results at 14 on settled orders.
   - Says worked, failed, inconclusive, or needs more data. No verdict under 30 clicks and 3 orders, and an increase needs 10 orders to count as a win.
   - Two changes in one campaign at once can't be credited. It reverts the later one first.

11. `amazon-ads-report-migration-check`
   - Says which old reports move to unified reporting, which move with changes, and which have no new version yet.
   - Gives the new name of each column you use and how well that name is sourced. A name with no source is confirmed only when old and new exports of the same dates match.
   - Ends with a dated checklist: what to run before 17 December 2026 and what to download before 31 January 2027. Never changes the account.

12. `amazon-ads-live-review`
   - Reviews live Sponsored Products campaigns through any Amazon Ads MCP server, or from exports without one.
   - Checks budget changes, recent drift, inventory, Featured Offer / Buy Box, and BSR, then labels each ASIN or campaign Grow, Fix Before Scaling, Protect, Monitor, or Blocked.
   - Read-first. No writes without explicit approval.

13. `case-camouflage-skill`
   - Lives under `skills/case-camouflage-skill`.
   - Replaces real brand, product, campaign, and keyword names with masked labels. The KPIs stay exact, so the result is safe to share publicly.
   - Ships a Python package under `src/case_camouflage_skill/` for masking, metric validation, leak scanning, and tests.
   - Never changes Amazon Ads. It outputs a masked list of proposed changes, and the real IDs stay in a private file.

14. `amazon-break-even-acos-profit-check`
   - Break-even ACoS = contribution before ads / product sales, per SKU, from the settlement report, ad spend, and your own COGS. Shows the list-price figure next to it.
   - Counts refunds, coupons, and fees. Leaves out taxes, storage, and the advertising line in the settlement, so ads are not counted twice.
   - Says which SKUs make money after ads, which lose it because of ads, and which lose it before ads. No costs from you: `NEEDS_DATA`. Never changes the account.

15. `amazon-delivery-promise-bid-review`
   - Compares the delivery promise shoppers see for your ASIN with the other organic top 10 results, per keyword and ZIP code. Works with any source of promise checks.
   - A stable promise is already in revenue per click, so bids stay with the bid check. A promise that changed in the last 14 days gets one test step: at most 15% down or 10% up.
   - Sponsored Products has no delivery or location targeting, and the skill never invents one. A slow region is an inventory question. One ZIP code is `NEEDS_DATA`.

## Repository Layout

```text
amazon-*/                         Production skill folders
skills/                            New-style skill folders, including case-camouflage-skill
plugins/                           Claude plugin: a generated copy of the core skills (run make build-plugin)
.claude-plugin/                    Claude Code marketplace file that points to the plugin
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
