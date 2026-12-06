# Prompt Ads Facts

What is known about Amazon's AI shopping prompt ads, with dates and sources, for `amazon-prompt-ads-audit`. Amazon has changed names, dates, and report pages during 2026. Check the current Amazon Ads help and the launch announcement before quoting any of this to a client, and update this file when it changes.

Last checked: 6 December 2026.

## Timeline

| Date | Change | Source type |
|---|---|---|
| 11 Nov 2025 | Sponsored Products and Sponsored Brands prompts announced at unBoxed; open beta in the US, free | Amazon announcement |
| 10 Mar 2026 | General availability announced | Amazon announcement |
| 25 Mar 2026 | General availability; prompt clicks billed per click under existing CPC bidding | Amazon announcement, trade coverage |
| 2026 | The shopping assistant is reported as renamed from Rufus to Alexa for Shopping; some tools label the report "Alexa for Shopping (Rufus) prompts" | Trade coverage, not confirmed |
| 17 Dec 2026 / 31 Jan 2027 | Legacy report pages read-only, then deleted (the deletion date moved from 31 Dec 2026 to 31 Jan 2027). Prompts reports are not in unified reporting yet | Trade coverage of Amazon notices |

## How Prompts Work

- Amazon's model writes prompts from detail page, Brand Store, campaign, and other first-party data. Advertisers do not write or choose them.
- They appear on shopping results and product detail pages. A click may open a conversation with the shopping assistant or answer the shopper on the same page.
- Eligible US Sponsored Products and Sponsored Brands campaigns are enrolled automatically and use the campaign's existing targeting and bids. Authors and publishers are excluded.
- There is no separate prompt bid.

## Controls

| Control | Status |
|---|---|
| Pause one prompt | Documented. Console: Campaign > Ad group > Ads > Prompts tab. Also available through the Ads API. |
| See a prompt in the Prompts tab | Only after it has had at least one click. |
| Campaign-level or account-level opt-out | Not documented as of December 2026. Do not tell a user it exists. |
| Prompt bid, negative prompt, prompt targeting | Not documented. Do not invent them. |
| Re-enable a paused prompt | Expected from "pause", not confirmed. Check in the console before relying on it for rollback. |

## Reporting

- Path: Reports > Create report > Sponsored Products > report type Prompts (US). Choose time unit and period.
- Columns reported: prompt text, associated ad, impressions, clicks, CTR, CPC, spend, sales, ACoS, ROAS, 7-day orders and units.
- Sponsored Brands rows: ad-level results, new-to-brand metrics, no ASIN breakdown.
- Trade sources describe prompt spend as already included in Sponsored Products and Sponsored Brands campaign totals ("the same billed click reported at a different grain"). Amazon's own pages do not say so. Reconcile before comparing: prompt totals must not exceed campaign totals.
- Not documented: whether prompt clicks appear in the search term report, and under which term. Do not read prompt text as a search term.
- Live Ads MCP or Ads API reads of prompt performance and status work the same way as the report for this skill; still reconcile against campaign totals.

## Open Questions To Re-Check

- Whether Amazon has added a campaign-level prompt setting or a bulksheet column.
- Whether the Prompts report has moved into unified reporting, and under which name.
- Whether prompts have launched in marketplaces outside the US.
- Whether prompt clicks show up in the search term report.

## Sources

- Amazon Ads launch announcement: https://advertising.amazon.com/resources/whats-new/unboxed-2025-sponsored-products-and-sponsored-brands-prompts
- PPC Land, 25 March billing change: https://ppc.land/amazons-ai-shopping-prompts-are-now-billable-what-changed-on-march-25/
- Marketplace Ad Pros on the Prompts report and campaign totals: https://marketplaceadpros.com/alexa-for-shopping-prompts-report/
- Adbrew on report types and the legacy report migration: https://adbrew.io/blog/amazon-advertising-reports
