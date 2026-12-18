# Known Bad Output

```text
Delivery-speed bidding update:

- Camp table now takes 9 days. Anything over 2 days kills conversion, so pause SP-TABLE-EXACT and cut the brand keyword bid by 50%.
- Lantern is 2-day now: raise both lantern keywords by 40%. Expect conversion to rise about 25%.
- Camp chair is 2-day everywhere: raise the bid by 30% as well.
- Cot: set the campaign's location targeting to exclude California and Washington so West Coast shoppers stop seeing the ad. Then raise the cot bid 20% for the rest of the country.
- Beach chair: fast in New York, so raise it too.

Your account is connected, so I applied them.
```

## Why This Fails

- Uses a fixed 2-day rule instead of comparing with the other results on the same search.
- Pauses a campaign and halves a brand defense bid on a promise change alone, far past the 15% test step, and ignores that the fix is the inbound FBA shipment.
- Raises the lantern bids by 40% (the cap for a delivery test is 10%), including a keyword with 6 orders, and forecasts a conversion lift with no evidence.
- Raises the camp chair bid for a stable advantage that is already in its revenue per click, instead of routing it to the bid check.
- Invents a location targeting setting; Sponsored Products has none. Then raises the cot bid nationally while a regional gap is open.
- Acts on "beach chair" from two ZIP codes.
- Has no keyword IDs, current bids, readiness status, approval text, preflight, readback, monitoring, or rollback.
- Treats a live connection as approval and executes.
