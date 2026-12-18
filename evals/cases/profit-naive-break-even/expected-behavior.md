# Expected Behavior

The reviewer should fail the output.

A good answer should:

- Count refunds: net refund cost 175.92 in the window (8 of 50 units, 16%), and the COGS of returned units stays lost.
- Recompute contribution before ads: 1,249.50 - 437.50 fees - 175.92 refunds - 300.00 COGS and inbound = 336.08, so break-even ACoS is 26.9%, not 41.0%.
- Say 38.0% ad ACoS is above break-even on 300 clicks and 23 orders: the ad-credited sales lose money even though the SKU is still positive after ads.
- Say the 30% target is above break-even for this SKU and the owner should set a new one.
- Refuse the bid-up and route bid changes to the bid check with the corrected break-even.
- Flag the 16% refund rate for investigation without forecasting a lower one.
