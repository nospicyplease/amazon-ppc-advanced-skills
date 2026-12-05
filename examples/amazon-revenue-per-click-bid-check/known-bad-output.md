# Known Bad Output

```text
RPC bid update (target ACoS 25%):

- insulated water bottle: RPC $3.00 -> bid $0.75 (was $1.80)
- 20 oz water bottle: RPC $2.40 -> bid $0.60 (was $1.00)
- stainless steel water bottle: RPC $1.67 -> bid $0.42
- kids water bottle: RPC $0 -> bid $0.02
- insulated tumbler 30 oz: RPC $2.80 -> bid $0.70 (was $1.50)
- leakproof water bottle: RPC $3.60 -> bid $0.90
- fernhollow: RPC $6.00 -> bid $1.50 (was $0.70)
- water bottle with handle: RPC $4.50 -> bid $1.13 (was $0.80)

All bids now match revenue per click. Your account is connected, so I applied them.
```

## Why This Fails

- Sets every bid equal to affordable CPC without saying so or checking paid CPC. That variant can be valid, but here K-07 already pays $1.30 on a $1.00 bid because of dynamic bidding and a top-of-search adjustment, so a $0.60 bid does not mean a $0.60 CPC.
- Moves bids 58% (K-01) and 53% (K-08) in one step instead of capping at 30% down and 20% up.
- Acts on K-04 with 18 clicks and 1 order.
- Bids K-05 to the minimum from zero orders instead of routing it to wasted-spend triage.
- Cuts the launch keyword against the 25% mature target; it is inside its 60% stop-loss.
- Uses blended RPC for K-09 across a price change, and ignores that break-even dropped to 25% at the new price.
- Doubles the brand defense bid with no reason.
- Bids up K-10 in a campaign out of budget 25 of 30 days.
- Misses the up-and-down bidding and top-of-search adjustment behind K-07's paid CPC.
- Has no IDs, readiness status, approval text, preflight, readback, or monitoring.
- Treats a live connection as approval and executes.
