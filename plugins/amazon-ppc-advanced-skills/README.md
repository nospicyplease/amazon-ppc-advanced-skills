# Rocketcart PPC Skills for Amazon Ads

Made by [Rocketcart](https://rocketcart.io). 5 open-source skills for Amazon Ads PPC. Give Claude an exported report and a skill returns a list of exact changes: what to cut, fund, or leave alone, with the evidence for each row.

Source, examples, and tests: https://github.com/nospicyplease/amazon-ppc-advanced-skills

## Install

In Claude Code:

```text
/plugin install rocketcart-ppc-skills --marketplace nospicyplease/amazon-ppc-advanced-skills
```

## Skills

| Skill | Use it when |
|---|---|
| `amazon-wasted-spend-triage` | Spend or ACoS is too high and you want to know what to negate, bid down, or pause. |
| `amazon-revenue-per-click-bid-check` | Bids look too high or too low. Compares each bid with revenue per click x target ACoS. |
| `amazon-budget-reallocation-planner` | You want to move budget from weak campaigns to strong ones without raising the total. |
| `amazon-placement-optimization-review` | You want to check top of search, product page, and off-Amazon placement modifiers. |
| `amazon-break-even-acos-profit-check` | You want break-even ACoS and profit after ads per SKU. |

## What the plugin does and does not do

- The skills are instructions and reference files. They read the reports you attach and write their analysis in the chat.
- The plugin has no hooks, no MCP servers, and sends no data anywhere.
- The plugin holds no scripts or programs, only Markdown and JSON.
- No skill in this plugin changes your account. They propose changes for you to make.

## More skills

The GitHub repo has 10 more skills, including search term harvesting, performance drop diagnosis, post-change review, prompt ads, report migration, and delivery promise checks. Install them from the repo.

## License

MIT. See `LICENSE`.
