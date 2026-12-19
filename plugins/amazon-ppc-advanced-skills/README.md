# Amazon PPC Advanced Skills

15 skills for Amazon Ads PPC. Give Claude an exported report and a skill returns a list of exact changes: what to cut, fund, harvest, or leave alone, with the evidence for each row.

Source, examples, and tests: https://github.com/nospicyplease/amazon-ppc-advanced-skills

## Install

In Claude Code:

```text
/plugin install amazon-ppc-advanced-skills --marketplace nospicyplease/amazon-ppc-advanced-skills
```

## Skills

| Skill | Use it when |
|---|---|
| `amazon-wasted-spend-triage` | Spend or ACoS is too high and you want to know what to negate, bid down, or pause. |
| `amazon-revenue-per-click-bid-check` | Bids look too high or too low. Compares each bid with revenue per click x target ACoS. |
| `amazon-budget-reallocation-planner` | You want to move budget from weak campaigns to strong ones without raising the total. |
| `amazon-search-term-harvest-planner` | You want to move converting search terms to exact match and route them correctly. |
| `amazon-placement-optimization-review` | You want to check top of search, product page, and off-Amazon placement modifiers. |
| `amazon-ads-performance-drop-diagnosis` | Sales or ACoS got worse and you want to know why. |
| `amazon-post-change-learning-review` | You want to know if last week's or last month's changes worked. |
| `amazon-prompt-ads-audit` | You want to see what Amazon's AI shopping prompt ads cost and earn. |
| `amazon-break-even-acos-profit-check` | You want break-even ACoS and profit after ads per SKU. |
| `amazon-delivery-promise-bid-review` | You want to check bids against delivery speed. |
| `amazon-ads-report-migration-check` | You are moving from legacy Sponsored ads reports to unified reporting. |
| `amazon-growth-opportunity-finder` | You want a ranked list of growth opportunities. |
| `amazon-account-growth-operating-system` | You want a weekly account plan. |
| `amazon-ads-live-review` | You have an Amazon Ads MCP server connected and want a live review. |
| `case-camouflage-skill` | You want to share results publicly with brand, ASIN, and campaign names masked. |

## What the plugin does and does not do

- The skills are instructions and reference files. They read the reports you attach and write their analysis in the chat.
- The plugin has no hooks, no MCP servers, and sends no data anywhere.
- `amazon-delivery-promise-bid-review` includes a small local Python script (`scripts/delivery_position.py`) that Claude may run on your attached files.
- If you connect your own Amazon Ads MCP server, `amazon-ads-live-review` and `amazon-search-term-harvest-planner` can read live data through it. The harvest planner applies only the rows you approve by ID. No other skill changes your account.

## License

MIT. See `LICENSE`.
