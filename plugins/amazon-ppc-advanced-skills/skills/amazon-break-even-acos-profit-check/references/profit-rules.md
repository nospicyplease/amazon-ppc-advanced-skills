# Profit Rules

Settlement mapping, formulas, and edge cases for `amazon-break-even-acos-profit-check`. Defaults are starting points; state any rule the operator changes.

## Settlement Line Mapping (Flat File V2)

Each row has `transaction-type`, `amount-type`, `amount-description`, `amount`, `posted-date`, `sku`, and `quantity-purchased`. The first row of each settlement carries `total-amount` and no line detail. Classify every row into one bucket. Amounts are signed as Amazon posts them: money to the seller is positive.

| Bucket | Typical rows | Use |
|---|---|---|
| Product sales | `Order` / `ItemPrice` / `Principal`; `Order` / `Promotion` / `Principal` (negative) | `product_sales`. Units from `quantity-purchased` on principal rows. |
| Shipping charged | `ItemPrice` / `Shipping`, `ShippingChargeback` fee | Merchant-fulfilled only; net them as a fee line. |
| Tax | `ItemPrice` / `Tax`, `ShippingTax`, `GiftWrapTax`; `ItemWithheldTax` / `MarketplaceFacilitatorTax-*` | Exclude. Check they net to about zero per SKU in the US. |
| Amazon fees | `ItemFees` / `Commission`, `FBAPerUnitFulfillmentFee`, `FBAWeightBasedFee`, `FixedClosingFee`, `VariableClosingFee`, `DigitalServicesFee` | `amazon_fees`, per SKU. |
| Refunds | `Refund` rows: principal and promotion reversals, `Commission` credit, `RefundCommission` fee, tax reversals | `net_refund_cost` = refunded principal - promotion reversed - commission credit + refund fee (as a cost). Tax reversals excluded. |
| Account-level | `other-transaction`: `Storage Fee`, `Subscription Fee`, `LongTermStorageFee`, inbound placement or transportation fees, `Removal` fees | Below the line unless the seller asks to allocate. |
| Reimbursements | `WAREHOUSE_DAMAGE`, `WAREHOUSE_LOST`, `REVERSAL_REIMBURSEMENT`, `Goodwill` | Below the line. One-off, not unit economics, even when a SKU is attached. |
| Ad charges | `Cost of Advertising`, `ServiceFee` lines for advertising | Exclude. Ad spend comes from the ads reports. |
| Unknown | Any description not listed here | List with totals in the output. Do not guess a bucket. |

Amazon names vary by marketplace and change over time. When a description is not in this table, show it and its total, and ask.

## Formulas

All money is for the same window and currency. Costs below are positive numbers.

- `units                    = sum of quantity on Order principal rows`
- `product_sales            = Order principal + Order promotion            (promotion is negative)`
- `amazon_fees              = -(Order fee rows)`
- `net_refund_cost          = -(Refund principal + Refund promotion + Refund commission credit + RefundCommission)`
- `cogs_total               = units x COGS per unit                        (returned units not resold stay lost)`
- `other_unit_costs         = units x (inbound + any other per-unit cost the seller gives)`
- `contribution_before_ads  = product_sales - amazon_fees - net_refund_cost - cogs_total - other_unit_costs`
- `contribution_per_unit    = contribution_before_ads / units`
- `break_even_acos          = contribution_before_ads / product_sales`
- `naive_break_even_acos    = (price - commission - FBA fee - COGS - inbound) / price, at list price, no refunds or promotions`
- `ad_spend                 = all ad spend for the SKU from the ads reports (SP + SB + SD where split)`
- `ad_acos                  = ad_spend / ad-attributed sales`
- `tacos                    = ad_spend / product_sales`
- `profit_after_ads         = contribution_before_ads - ad_spend`
- `margin_after_ads         = profit_after_ads / product_sales`
- `target_for_profit        = break_even_acos - desired margin after ads   (only when the seller gives that margin)`

Account roll-up: add profit after ads for SKUs with costs, subtract unallocated ad spend, then below-the-line lines. List SKUs without costs separately with their contribution before COGS; do not add them in.

`profit_after_ads` is profit after variable costs and ads, before storage, subscriptions, overheads, and income tax. Call it that. Do not call it net profit.

Why both ACoS and TACoS: `profit_after_ads > 0` exactly when TACoS is below break-even ACoS. Ad ACoS above break-even means the ad-credited sales lose money even if the SKU as a whole is profitable.

## Refunds And Returns

- Refunds post when the customer is refunded, often in a later settlement than the order. A refund rate from one window is `refund units / units` for that window, which is fine at 20 or more units and noisy below.
- Below 20 units, use the seller's expected return rate if given, else report the window's refunds and mark confidence `low`.
- Returned units are lost by default. If the seller says returns are resold, add back COGS for refunded units and say so.
- A refund rate above twice the account's rate for similar SKUs, or above 10%, is worth an `investigate` row: it is often the biggest single drag on break-even. Show what refunds cost in the window. Do not forecast a lower rate.

## Joining Ads To SKUs

- Join on SKU when the ad report has it, else on ASIN through the seller's SKU to ASIN map. Several SKUs on one ASIN (FBA and merchant-fulfilled) are added together and reported at ASIN level.
- Use 7-day attributed sales for Sponsored Products and 14-day for Sponsored Brands and Display unless the reports say otherwise, and do not add sales across different attribution windows without saying so.
- Unsplit Sponsored Brands or Display spend stays `unallocated`. For each SKU it could belong to, report profit after ads with all of it. If any verdict flips, the SKU's verdict carries "depends on unallocated spend" and confidence `medium` at most.
- Ad sales can exceed what the settlement shows for a SKU (attribution includes halo and brand purchases). Use ad sales only for ad ACoS, never as product sales.

## Gates, In Order

1. **Costs present.** Missing COGS or inbound: `NEEDS_DATA`, `get_costs`.
2. **Settlement coverage.** Fewer than 14 days or a partial settlement period: confidence `low`.
3. **Unit sample.** Fewer than 20 units: break-even is shown with confidence `low`.
4. **Contribution sign.** Zero or negative: `losing_before_ads`, `fix_unit_economics`.
5. **Launch role.** Inside the stop-loss: `launch_hold` with the launch end date (90 days from launch unless the seller says otherwise).
6. **Ad sample.** Fewer than 30 clicks or 3 orders on the SKU's ads: no ads verdict, "low sample".
7. **Verdict.** `profitable`, `ads_above_break_even`, or `losing_after_ads`.
8. **Unallocated spend test.**
9. **Target check.** Target ACoS above a mature SKU's break-even: `review_target_acos`.

## Routing

| Finding | Route to | What to hand over |
|---|---|---|
| Ad ACoS above break-even with 30 clicks and 3 orders | `amazon-revenue-per-click-bid-check` | Break-even ACoS as the ceiling; the target the owner picks |
| Ad ACoS well under target and break-even, 10 or more ad orders | `amazon-revenue-per-click-bid-check` (increase candidates) | Break-even as the ceiling; budget and inventory gates still apply |
| `losing_before_ads` with ad spend | `amazon-budget-reallocation-planner` or `amazon-wasted-spend-triage` | Contribution per unit is negative, so every ad order loses money |
| High refund rate | Owner (listing, product, packaging) | Refund units, rate, and cost in the window |

## Edge Cases

- **Price, coupon, or deal change in the window.** Report break-even for each price period when each has 20 or more units; otherwise report the blended figure and say it mixes prices. A coupon that makes contribution negative is the finding.
- **Bundles and multi-packs.** COGS per sellable unit, as the seller lists it.
- **Merchant-fulfilled.** The seller's shipping cost per unit is a unit cost; shipping charged to the customer is revenue.
- **Several currencies or marketplaces.** One output per marketplace. Do not convert.
- **Negative settlement.** It still holds the same rows. The bank transfer is not profit.
