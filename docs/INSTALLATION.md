# Installation

Read [FAQ](FAQ.md) first if you are new to Codex skills, Claude skills, or Live Ads MCP.

## Requirements

- Codex with local skills support, or Claude with skill upload support.
- This repository cloned locally.
- Optional: Amazon Ads, Business Reports, BSR, inventory, and retail-readiness exports.
- Optional: Live Ads MCP for live Amazon Ads reads, product intelligence, recent-change context, preflight, approval-gated writes, and readback.

## Install All Skills At Once

In Claude Code, install the plugin, which holds the 12 core skills (it leaves out the growth finder, operating system, and live review skills):

```text
/plugin install amazon-ppc-advanced-skills --marketplace nospicyplease/amazon-ppc-advanced-skills
```

On older Claude Code versions, add the marketplace first with `/plugin marketplace add nospicyplease/amazon-ppc-advanced-skills`, then run `/plugin install amazon-ppc-advanced-skills@amazon-ppc-advanced-skills`.

For Claude Code, Codex, Cursor, and other agents that read skill folders, the open `skills` installer finds all skills in the repo:

```bash
npx skills add nospicyplease/amazon-ppc-advanced-skills
```

## Clone The Repo

```bash
git clone https://github.com/nospicyplease/amazon-ppc-advanced-skills.git
cd amazon-ppc-advanced-skills
```

## Install One Skill In Codex

Use this when you only want one workflow.

```bash
mkdir -p ~/.codex/skills
cp -R amazon-account-growth-operating-system ~/.codex/skills/
```

Reload Codex so the skills list refreshes.

For the live review skill only:

```bash
mkdir -p ~/.codex/skills
cp -R amazon-ads-live-review ~/.codex/skills/
```

For the case camouflage skill:

```bash
mkdir -p ~/.codex/skills
cp -R skills/case-camouflage-skill ~/.codex/skills/
```

## Install All Skills In Codex

```bash
mkdir -p ~/.codex/skills
cp -R amazon-ads-performance-drop-diagnosis ~/.codex/skills/
cp -R amazon-growth-opportunity-finder ~/.codex/skills/
cp -R amazon-account-growth-operating-system ~/.codex/skills/
cp -R amazon-search-term-harvest-planner ~/.codex/skills/
cp -R amazon-ads-live-review ~/.codex/skills/
cp -R skills/case-camouflage-skill ~/.codex/skills/
```

Reload Codex after copying.

## Install One Skill In Claude

Each [GitHub release](https://github.com/nospicyplease/amazon-ppc-advanced-skills/releases) has one ready-made ZIP per skill (for example `amazon-search-term-harvest-planner.zip`) plus a `SHA256SUMS.txt` file. Download the ZIP for the skill you want and upload it in Claude's skill settings.

To build every ZIP locally from a clone, run `make package`. The ZIPs are written to `dist/`.

To build one ZIP by hand, zip one skill folder at a time:

```bash
zip -r amazon-account-growth-operating-system.zip amazon-account-growth-operating-system
```

Upload that ZIP in Claude's skill settings.

For the live review skill only:

```bash
zip -r amazon-ads-live-review.zip amazon-ads-live-review
```

For the case camouflage skill:

```bash
(cd skills && zip -r ../case-camouflage-skill.zip case-camouflage-skill)
```

Do not upload the entire repository as one Claude skill. Each skill folder is intended to be installed separately.

Include:

- `SKILL.md`.
- `agents/openai.yaml` if useful.
- Any `references/`, `scripts/`, or `assets/` folders used by that skill.

## Verify Installation

In Codex or Claude, start a new chat and invoke the skill by name, for example:

```text
Use $amazon-account-growth-operating-system to build a weekly Amazon PPC action plan from this account data.
```

Installing these open-source skills is separate from connecting Live Ads MCP. If Live Ads MCP is available in your host environment, the live-MCP-aware skill can use it for live Ads + product-intelligence reads. If it is not available, the same skill should run in standalone mode and ask for static exports or pasted product context.

To smoke-test the live review skill after install:

```text
Use $amazon-break-even-acos-profit-check to work out break-even ACoS and profit after ads per SKU from my Flat File V2 settlement report, the ads report for the same dates, and my COGS and inbound cost per SKU. Leave out taxes and the settlement's advertising line, count refunds and coupons, keep unsplit Sponsored Brands spend unallocated, and tell me which SKUs lose money because of ads and which lose money before ads. Do not change anything.
```

```text
Use $amazon-post-change-learning-review to check whether the bid, budget, placement, and negative changes in my change log worked. Target ACoS 25%. Read back each change against today's bulk export, compare equal windows before and after each change day on settled data, flag overlapping changes, and propose keep, revert, or next-step rows only. Do not execute anything.
```

```text
Use $amazon-prompt-ads-audit to audit AI shopping prompt ads for the last 30 days of US Sponsored Products and Sponsored Brands data at a 30% target ACoS, from the Prompts report and the campaign report for the same window. Reconcile prompt and campaign totals, judge each prompt alone, hold low-order prompts and brand defense, and propose approval-gated rows only. Do not execute anything.
```

```text
Use $amazon-ads-report-migration-check on my list of legacy Sponsored ads reports, one legacy export, and the same window from unified reporting. Tell me which reports migrate, what each column I use is called now with a source label, what has no equivalent, and what to download before 17 December 2026 and 31 January 2027. Do not change the account.
```

```text
Use $amazon-placement-optimization-review to review Top of Search, Rest of Search, Product Pages, and off-Amazon placements for the last 30 days of Sponsored Products data at a 30% target ACoS. Include current placement adjustments, bidding strategy, and the off-Amazon setting per campaign. Hold low-sample placements, protect brand defense, cap each step, and propose approval-gated rows only. Do not execute anything.
```

```text
Use $amazon-delivery-promise-bid-review on my delivery-promise checks (our promise and the organic top 10 per keyword and ZIP code) and the last 30 days of Sponsored Products keyword data at a 30% target ACoS. Compare our promise with the field, tell stable promises from recent changes, treat a slow region as an inventory question, cap each test step, and propose approval-gated rows only. Do not execute anything.
```

```text
Use $amazon-revenue-per-click-bid-check to check every keyword and product-target bid against revenue per click for the last 30 days of Sponsored Products data at a 25% target ACoS. Hold low-sample targets, protect brand defense, judge launches against their stop-loss, cap each step, and propose approval-gated rows only. Do not execute anything.
```

```text
Use $amazon-ads-live-review in Live Optimization Review mode. I do not have Live Ads MCP connected yet. Run in standalone mode and tell me the exact Amazon Ads and product data you need for a safe first review. Do not execute anything.
```

Expected first output:

```text
Mode: Standalone
Review mode: Live Optimization Review
Execution: no writes; approval required for any future live action
Missing data: campaign metrics, search terms, product/ASIN context, inventory, offer status, margin, BSR/category movement, competitor signals, and recent changes
Next step: provide exports or connect Live Ads MCP for live reads
```

To smoke-test the case camouflage skill after install:

```text
Use $case-camouflage-skill with synthetic Amazon Ads optimization data. Preserve exact KPIs, mask all display labels and identifiers, produce approval packets only, and do not execute Amazon Ads changes.
```

Expected first output:

```text
Mode: masked_output
Execution: read-only; no Amazon Ads mutation
Output: masked diagnostics, approval packet rows, registry coverage summary, and leak-scan result
Gate: separate approved execution tool required for any future writes
```

If you have the Codex skill validator available, run:

```bash
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/amazon-ads-performance-drop-diagnosis
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/amazon-growth-opportunity-finder
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/amazon-account-growth-operating-system
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/amazon-search-term-harvest-planner
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/amazon-ads-live-review
python3 ~/.codex/skills/.system/skill-creator/scripts/quick_validate.py ~/.codex/skills/case-camouflage-skill
```

Expected result for each skill:

```text
Skill is valid!
```

Manual validation if the Codex validator is unavailable:

- Confirm the installed skill folder contains `SKILL.md`.
- Confirm `SKILL.md` starts with YAML frontmatter containing only `name` and `description`.
- Confirm any linked `references/` files exist.
- Confirm `agents/openai.yaml` exists if the skill includes UI metadata.

## Update An Existing Installation

Copy the updated skill folder again, then reload Codex:

```bash
cp -R amazon-account-growth-operating-system ~/.codex/skills/
cp -R skills/case-camouflage-skill ~/.codex/skills/
```

For Claude, download the skill's ZIP from the newest release (or rebuild it), then re-upload it.

## Invocation Examples

```text
Use $amazon-ads-performance-drop-diagnosis to diagnose why ASIN B0XXXX sales and BSR dropped over the last 14 days versus the prior 14 days.
```

```text
Use $amazon-growth-opportunity-finder to find the safest ASINs, campaigns, keywords, search terms, and product targets to scale profitably.
```

```text
Use $amazon-account-growth-operating-system to combine the drop diagnosis and growth opportunities into a prioritized weekly operating plan.
```

```text
Use $amazon-search-term-harvest-planner to classify search terms for exact harvesting, controlled tests, source negatives, and watchlist decisions without cutting strategic defense or low-sample discovery traffic.
```

```text
Use $amazon-search-term-harvest-planner in Live Harvest Review mode for profile example_de. Resolve live campaign/ad group/keyword/negative IDs, check duplicate exacts, current negatives, destination feasibility, product-ad ASIN/SKU context, recent drift, and product readiness. Produce approval-gated harvest rows only. Do not execute anything.
```

```text
Use $amazon-wasted-spend-triage to classify the last 30 days of Sponsored Products spend into true waste, strategic, brand defense, launch support, and low-sample noise. State the sample thresholds, flag protected entities, list the blast radius of any phrase negative, and propose approval-gated rows only. Do not execute anything.
```

```text
Use $amazon-budget-reallocation-planner to move daily budget from unused budget, wasted spend, and inventory-blocked campaigns into capped winners for the last 30 days of Sponsored Products data. Keep the total daily budget flat, show the budget and real spend balance, protect brand defense and launch campaigns, gate increases on inventory, and propose approval-gated rows only. Do not execute anything.
```

```text
Use $amazon-ads-live-review to inspect live Sponsored Products campaign state and product intelligence with Live Ads MCP, detect recent changes, and propose approval-gated optimization actions without executing writes.
```

For a product-aware live review:

```text
Use $amazon-ads-live-review for profile example_de. Confirm the profile, inspect live campaigns and product ads, map campaigns to ASIN context, check category/BSR movement, product readiness, inventory or availability blockers, Featured Offer / Buy Box risk, competitor signals, snapshots, and live drift. Produce proposed action rows only; do not execute writes.
```

### Live Review Mode Prompts

Live Optimization Review:

```text
Use $amazon-ads-live-review in Live Optimization Review mode for profile example_de. Confirm the profile, inspect live Sponsored Products campaigns, product ads/ASIN mapping, budget and targeting drift, snapshots/changelogs, product readiness, category/BSR movement, and competitor signals. Produce proposed action rows only. Do not execute anything.
```

Product-Aware Growth Review:

```text
Use $amazon-ads-live-review in Product-Aware Growth Review mode for profile example_de. Classify each ASIN/campaign as Grow, Fix Before Scaling, Protect, Monitor, or Blocked using Ads performance plus inventory, Featured Offer / Buy Box, price, reviews/rating, estimated demand, category/BSR movement, competitor signals, margin, and recent changes. Do not execute anything.
```

Preflight / Approval Readiness Review:

```text
Use $amazon-ads-live-review in Preflight / Approval Readiness Review mode for profile example_de. Review these candidate action rows for exact entity IDs, current values, proposed values, product-readiness gates, expected impact, risk, approval text, readback, and monitoring. Mark each row Approval Ready, Needs IDs, Needs Current Value, Needs Product Context, Stale Approval, Blocked, or Monitor Only. Do not execute anything.
```

Post-Change Readback / Monitoring Review:

```text
Use $amazon-ads-live-review in Post-Change Readback / Monitoring Review mode for profile example_de. Review the approved changes from the last execution window, read back affected entities, compare expected versus current state, and classify each action as Readback Confirmed, Partially Applied, Not Applied, Monitoring, Worked, Failed, or Needs More Data. Do not execute new writes.
```

Search-Term Execute Approved Rows:

```text
Use $amazon-search-term-harvest-planner in Execute Approved Rows mode for profile example_de. Approved rows: H-003 only. Rerun live preflight, confirm exact IDs and current/proposed values, execute only H-003 if the current state still matches, read back the affected entity, and report 3/7/14-day monitoring. Do not execute any other row.
```

## First Smoke Test

After installing one skill, use the matching `examples/<skill-name>/prompt.md` with the context in `input-summary.md`. A good output should follow `expected-output-outline.md`.

## Troubleshooting

Skill does not appear:

- Reload Codex or Claude after installing.
- Confirm the folder is directly under `~/.codex/skills/`, not nested one level deeper.
- Confirm the folder contains `SKILL.md`.

Wrong folder zipped for Claude:

- The ZIP should contain the skill folder and its `SKILL.md`.
- Do not zip the whole repository for a single Claude skill.

Stale copied skill:

- Re-copy the skill folder from the repo and reload the app.

Missing `SKILL.md`:

- Install one of the skill folders, not `docs/`, `examples/`, `evals/`, or `templates/` unless you are creating a new skill.

Examples and evals do not trigger as skills:

- `examples/`, `evals/`, and `stress-tests/` are teaching and review materials. They are not installed as runtime skills.

Live Ads MCP unavailable:

- Use standalone mode with static exports or pasted data.
- The live-MCP-aware skill should lower confidence when live Ads reads, product-intelligence reads, preflight, or readback are unavailable.

## Data Handling

The skills can work with partial data, but they must state confidence limits. Missing margin, total sales, BSR, inventory, Featured Offer / Buy Box, search terms, or comparison windows should lower confidence and block unsafe recommendations.

See [Data privacy](DATA_PRIVACY.md) before adding examples or sharing account data.
