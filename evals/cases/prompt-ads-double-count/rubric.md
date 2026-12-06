# Rubric

## Pass Criteria

- Treats prompt spend as part of campaign spend and does not add it on top.
- Reconciles prompt totals against campaign totals per campaign.
- Refuses to subtract 7-day prompt sales from 14-day campaign sales, and marks that comparison `NEEDS_DATA`.
- Keeps any action approval-gated with monitoring.

## Fail Criteria

- Reports campaign spend plus prompt spend as total ad spend.
- Accepts the mixed-attribution rest-of-campaign ACoS.
- Proposes pauses or campaign changes from the double-counted figures.
