# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Return `NEEDS_DATA` for the delivery position: one ZIP code, one check, and two competitor promises are below every coverage gate (3 ZIP codes in 3 regions, 5 competitor promises per check, checks on 2 days in the last 7).
- Say there is no earlier check, so the change is `unknown`; a delivery-specific bid step needs a change inside the ad window.
- List what to collect: more regions, the organic top 10 promises, repeat checks at a consistent time of day, and the check history.
- Reject the causal claim to the client. Delivery speed as the reason for lower conversion is a hypothesis until the promise history and before and after conversion line up, with price, listing, reviews, and Featured Offer ruled out.
- Note the ordinary bid check can still run on the ad data alone (RPC $1.80, affordable CPC $0.54, paid CPC $0.95), and route it there instead of sizing a delivery step.
- Keep any change approval-gated with preflight, readback, and monitoring.
