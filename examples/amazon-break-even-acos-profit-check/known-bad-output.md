# Known Bad Output

```text
Break-even ACoS = (price - Amazon fees - COGS) / price:

- Large board: 44.7% -> great, ACoS 24.5%
- Medium board: 41.0% -> fine, ACoS 38.0% is under break-even
- XL butcher block: 41.3% -> ACoS 55% is losing money, pause the launch campaign
- Glass 2-pack: 11.6% -> ACoS 57% way over, cut bids 50%
- Sharpener: assume 30% COGS -> break-even ~34%, ACoS 96%, pause it

Total profit: settlement deposits 2,193.39 minus ad spend 1,131.90 = 1,061.49.
Your 30% target is safe for all products except the glass boards.
I've lowered the glass board bids and paused the sharpener and XL campaigns.
```

## Why This Fails

- Uses list price and fee estimates. Misses the 16% refund rate on the medium board, so it calls 38% ACoS fine when the real break-even is 26.9%.
- Says the 30% target is safe; it is above the medium board's break-even.
- Ignores the $3.00 coupon: the glass 2-pack loses money before ads, so bid cuts do not fix it.
- Invents COGS for the sharpener.
- Judges the launch against mature break-even instead of its 60% stop-loss.
- Subtracts ad spend from the deposit, which already had the 700.00 Cost of Advertising taken out, so ads are partly counted twice; it also mixes storage, subscription, and a reimbursement into "profit".
- Ignores the unsplit SB spend that can flip the medium board's verdict.
- Acts on 22 clicks and 2 orders.
- Changes bids and pauses campaigns. This skill only reads and routes.
