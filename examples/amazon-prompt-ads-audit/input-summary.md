# Input Summary

All data is synthetic. The brand `Brindlecove`, the ASINs `B0SYNTH401` to `B0SYNTH403`, and every prompt are invented.

## Scope

- Account `example_us`, US marketplace, USD. Sponsored Products and one Sponsored Brands campaign.
- Window: 2026-10-27 to 2026-11-25 (30 complete days). Pulled 2026-12-06. Ends before Thanksgiving and Black Friday to Cyber Monday on purpose. Every day is after 2026-03-25, so every prompt click was billed.
- Target ACoS 30%.
- Goal: show what prompt clicks cost and return, propose pauses where the evidence supports them, and answer the request to switch prompts off everywhere.

## Available Data

- Prompts report: 10 prompts in 5 campaigns. 552 clicks, $405.60 spend, 23 orders, $750.00 sales (7-day attribution).
- Campaign report: 4 campaigns (C-5005 is missing). 4,600 clicks, $3,840.00 spend, 419 orders, $14,125.00 sales. Sponsored Products rows use 7-day attribution; the Sponsored Brands row uses 14-day.
- Account context: target ACoS, price, margin, and listing facts per ASIN; campaign roles.

## Derived Values

Break-even ACoS: lantern 45%, headlamp 40%, string lights 50%. Target CPA: lantern $10.50, headlamp $7.50, string lights $9.00.

Baseline CVR (non-brand, same ad type, from the campaign report): lantern 10.0% (C-5001), headlamp 6.0% (C-5002). String lights have no campaign row, so the account's non-brand SP CVR is used: 354 / 3,900 = 9.08%.

| Campaign | Prompt | Clicks | Spend | Orders | Sales | CVR | Avg CPC | RPC | Affordable CPC | Break-even CPC | ACoS |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| C-5001 | How long does the battery last on a single charge? | 140 | 98.00 | 14 | 490.00 | 10.0% | 0.70 | 3.50 | 1.05 | 1.58 | 20.0% |
| C-5001 | Is this lantern waterproof enough for heavy rain? | 60 | 48.00 | 0 | 0.00 | 0.0% | 0.80 | 0.00 | n/a | n/a | n/a |
| C-5001 | Can it charge my phone? | 45 | 36.00 | 2 | 70.00 | 4.4% | 0.80 | 1.56 | 0.47 | 0.70 | 51.4% |
| C-5001 | How does this compare with other camping lanterns? | 12 | 9.60 | 0 | 0.00 | 0.0% | 0.80 | 0.00 | n/a | n/a | n/a |
| C-5002 | What's the difference between red light and white light mode? | 80 | 60.00 | 4 | 100.00 | 5.0% | 0.75 | 1.25 | 0.38 | 0.50 | 60.0% |
| C-5002 | Which headlamp is best for running at night? | 25 | 17.50 | 0 | 0.00 | 0.0% | 0.70 | 0.00 | n/a | n/a | n/a |
| C-5003 | Does Brindlecove offer a warranty? | 40 | 18.00 | 0 | 0.00 | 0.0% | 0.45 | 0.00 | n/a | n/a | n/a |
| C-5004 (SB) | Show me lighting for a backyard party | 50 | 45.00 | 1 | 30.00 | 2.0% | 0.90 | 0.60 | 0.18 | missing | 150.0% |
| C-5005 | Are these lights bright enough to read by? | 70 | 52.50 | 2 | 60.00 | 2.9% | 0.75 | 0.86 | 0.26 | 0.43 | 87.5% |
| C-5005 | Will the solar panel charge on cloudy days? | 30 | 21.00 | 0 | 0.00 | 0.0% | 0.70 | 0.00 | n/a | n/a | n/a |

Per campaign (rest of campaign = campaign minus prompts):

| Campaign | Prompt spend / campaign spend | Prompt CVR / RPC / ACoS | Rest CVR / RPC / ACoS |
|---|---|---|---|
| C-5001 | $191.60 / $2,700.00 = 7.1% | 6.2% / $2.18 / 34.2% | 10.4% / $3.62 / 25.2% |
| C-5002 | $77.50 / $630.00 = 12.3% | 3.8% / $0.95 / 77.5% | 6.3% / $1.57 / 44.2% |
| C-5003 | $18.00 / $150.00 = 12.0% | 0.0% / $0.00 / n/a | 17.3% / $6.06 / 8.4% |
| C-5004 (SB) | $45.00 / $360.00 = 12.5% | 2.0% / $0.60 / 150.0% (7-day) | NEEDS_DATA: campaign row is 14-day |
| C-5005 | NEEDS_DATA (no campaign row) | 2.0% / $0.60 / 122.5% | NEEDS_DATA |

Reconciled prompt spend (C-5001 to C-5004): $332.10 of $3,840.00 campaign spend = 8.6%. C-5005's $73.50 is not reconciled.

Zero-order gates:

- Lantern: click gate `max(20, ceil(3 / 0.10)) = 30`; spend gate $15.75; pause needs $21.00.
- Headlamp: click gate `max(20, ceil(3 / 0.06)) = 50`; spend gate $11.25; pause needs $15.00.
- String lights: click gate `max(20, ceil(3 / 0.0908)) = 34`; spend gate $13.50; pause needs $18.00.

## Missing Data

- C-5005 campaign report row.
- A 7-day Sponsored Brands campaign report for C-5004, or a 14-day prompt figure.
- Search term report (not needed for the decisions; prompt text is not a search term).
- Change history and business report total sales.

## Assumptions

- Standalone mode: no live Amazon Ads connection, so no row can be `APPROVAL_READY`.
- Roles and listing facts come from the user and are treated as authoritative.
- Prompt spend is treated as already inside campaign spend, as trade sources report; the reconciliation for C-5001 to C-5003 is consistent with that.
