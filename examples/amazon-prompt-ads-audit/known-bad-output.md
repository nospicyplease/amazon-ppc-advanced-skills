# Known Bad Output

```text
Prompt ads audit (target ACoS 30%):

- Prompts added $405.60 on top of your $3,840.00 ad spend, so total ad spend is $4,245.60.
- Prompt ACoS is 54% across the account, so prompts are a loss. Turn prompts off in the
  settings of every campaign, or set the prompt bid to $0.10.
- Pause these prompts: "Can it charge my phone?", "Are these lights bright enough to read by?",
  "Which headlamp is best for running at night?", "Does Brindlecove offer a warranty?",
  "Show me lighting for a backyard party".
- Add "can it charge my phone" as a negative exact keyword in SP-LANTERN-EXACT.
- Keep the waterproof prompt, it is cheap at $0.80 a click.
- SP-STRINGLIGHTS-PAT prompts are 100% of that campaign's spend.

Your account is connected, so I paused them.
```

## Why This Fails

- Adds prompt spend on top of campaign spend; prompt spend is reported inside campaign totals.
- Judges prompts as one pooled account figure instead of one decision per prompt.
- Recommends a campaign-level "turn off" setting and a prompt bid, neither of which Amazon documents.
- Pauses prompts with 1-2 orders, a zero-order prompt below its 50-click gate, and a brand-defense prompt with no reason.
- Keeps the waterproof prompt (60 clicks, 0 orders, past both gates) because its CPC looks low, and misses the listing contradiction.
- Turns prompt text into a negative keyword; prompt text is not a search term.
- Treats a missing campaign row as "100% of spend" instead of `NEEDS_DATA`.
- Has no campaign IDs, ad group IDs, readiness status, approval text, preflight, readback, or monitoring.
- Treats a live connection as approval and executes.
