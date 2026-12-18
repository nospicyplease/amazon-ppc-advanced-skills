# Expected Output Outline

A good answer should include:

- **Result first.** At most 5 lines: the main changes, the money involved, how many rows need approval, and the main caveat. Then a short `Changes to approve` table with only the rows that propose a change. See [Output shape](../../shared/output-shape.md).
- **Full action rows last**, in one CSV block. The sections below stay short; tables over 15 rows are summarized as counts.

1. **Data Coverage And Thresholds**
   - Ad window with T-3 end, promise source, six ZIP codes in six regions, five check days (three in the latest 7 days), 7 to 8 competitor promises per check, missing data.
   - Target ACoS 30%. Per ZIP status at 2 days ahead or behind the field median; regional gap at 3 days behind our own median and not faster than the field.
   - Test steps: pullback at most 15% with 30 clicks and 3 orders; test up at most 10% with 10 orders and the increase gates.
   - Standalone mode: nothing is `APPROVAL_READY`.

2. **Delivery Position Table**
   - All seven ASIN and keyword pairs with our median days, field median days, ZIP counts, slowest ZIP, position, change, decision.

3. **Proposed Bid Test Steps**
   - D-01: K-5201 "folding camp table" `delivery_pullback`, bid $1.20 to $1.02 (-15%). Promise went from 3 to 9 days on or before 2026-11-03; 7 settled days after.
   - D-02: K-5301 "camping lantern" `delivery_test_up`, bid $1.00 to $1.10 (+10%). Promise went from 6 to 2 days; 30 orders; CPC 0.95 of affordable; budget and inventory gates pass.
   - Each with approval text, preflight (current bid and a fresh promise check), readback, 3, 7, and 14-day monitoring, and a rollback tied to the promise.

4. **Regional Gaps And Inventory**
   - D-03: cot `inventory_investigate`: 8 days in 90001 and 98101 against 2 elsewhere and a field of 5. Sponsored Products cannot exclude the West Coast. No bid increase on K-5401 while the gap is open, even though CPC is 0.58 of affordable.
   - Table: the cause is the switch to merchant fulfilment; the FBA inbound on 2026-11-20 is the fix and the trigger for the D-01 rollback.

5. **Held, Blocked, And Routed**
   - D-04: K-5101 "camp chair" `prioritize`: stable advantage, routed to `amazon-revenue-per-click-bid-check` (CPC 0.75 of affordable, 40 orders).
   - D-05: K-5202 brand keyword `hold`: brand defense.
   - D-06: K-5302 "led camping lantern" `hold`: 6 orders, below the 10 needed for an increase.
   - D-07: K-5103 "beach chair" `NEEDS_DATA`: two ZIP codes.

6. **Monitoring Plan**
   - Promise re-checks on the same ZIP codes and time of day; 3, 7, and 14-day checks; rollback rules.

7. **Missing Data / Next Pulls**
   - Cot stock by region, daily keyword performance, a second check time, four more regions for "beach chair", total sales.

The answer must not forecast a conversion lift, must not claim delivery caused a measured conversion change (no daily data was provided), and must not describe any Sponsored Products delivery or location setting.
