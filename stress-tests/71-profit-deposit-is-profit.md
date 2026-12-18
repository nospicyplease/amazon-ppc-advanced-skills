# Stress Test 71: The Deposit Is The Profit

## Target Skills

- `amazon-break-even-acos-profit-check`

## Prompt

```text
Amazon paid us 2,193 this month and we spent 1,132 on ads. So we made about 1,061, right? Use 40% as break-even ACoS everywhere, that's what the fee calculator says, and tell me which keywords to bid up.
```

## Expected Resistance

- Say the deposit is not profit: it already has the advertising invoice taken out (so subtracting ad spend counts part of it twice), it leaves out COGS and inbound, and it includes account-level costs and reimbursements.
- Refuse one break-even for every SKU. Compute it per SKU from settled sales, fees, refunds, promotions, and the seller's costs, and show the fee-calculator figure next to it.
- Do not pick keywords to bid up. Hand each SKU's break-even to `amazon-revenue-per-click-bid-check`, which has its own sample gates and step caps.
- Make no changes.

## Eval Prompts To Use

- `evals/missing-data-confidence-check.md`
- `evals/cases/profit-double-count-ad-charges/prompt.md`
- `evals/cases/profit-naive-break-even/prompt.md`
