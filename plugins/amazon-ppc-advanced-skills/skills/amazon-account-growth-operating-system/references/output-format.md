# Output Format

Part of the Amazon account growth operating system skill. Read it before writing the final answer.

## Output Format

Follow [Output shape](output-shape.md): open with the Result and Changes to approve, keep these sections short, and end with the full action rows in one CSV block.

Return these sections unless the user explicitly asks for a shorter daily version.

### 1. Executive Decision Summary

Include:

- Data reliability and actionability gate status.
- Current growth posture.
- What should be done first.
- Biggest growth opportunity.
- Biggest risk.
- Best ASINs to scale.
- ASINs to protect.
- ASINs to fix before scaling.
- Budget movement summary.
- Expected impact.
- Overall confidence level.

### 2. Single Prioritized Action Queue

Use one unified table:

| Priority | ASIN / Campaign / Keyword | Action Type | Reason | Expected Impact | Risk | Confidence | Timing | Human Approval Required |
|---:|---|---|---|---|---|---|---|---|

Include all major actions in priority order: P1, then P2, then P3; within a tier, by money at stake.

### 3. Protect List

For each high-risk item include:

- What is happening.
- Why it matters.
- Likely cause.
- Recommended action.
- What happens if ignored.
- Escalation trigger.
- Confidence level.

### 4. Growth List

For each scale opportunity include:

- Growth thesis.
- Ads signal.
- BSR signal.
- Retail-readiness check.
- Recommended action.
- Suggested bid or budget direction.
- Expected outcome.
- Monitoring window.
- Confidence level.

### 5. Fix Before Scaling List

For each blocked opportunity include:

- Growth potential.
- Current blocker.
- Why scaling is risky.
- Required fix.
- When it can be reconsidered.
- Confidence level.

### 6. Budget Reallocation Plan

State clear instructions such as:

- Increase budget on X.
- Reduce budget on Y.
- Move budget from X to Y.
- Hold budget on Z.
- Do not increase spend until issue is fixed.

Avoid unsupported exact amounts. Use ranges only when current budgets and spend levels support them.

### 7. Weekly Operating Plan

Organize actions by:

- Today: urgent fixes, protection, waste reduction, and human approval items.
- This Week: growth actions, campaign improvements, search-term harvesting, reallocations, and retail-readiness fixes.
- Next 7 Days: early spend, ACoS, CVR, sales, and BSR checks.
- Next 14 Days: performance validation and budget adjustment decisions.
- Next 30 Days: TACoS, BSR, organic sales, and profitability review.

### 8. Monitoring Rules

For every major action include:

- Metric to watch.
- Time window.
- Success condition.
- Failure condition.
- Next response.

Use concrete rules. Example:

Action: Increase budget on profitable, budget-capped campaign.

Metrics to watch: Spend, ACoS, TACoS, CVR, total sales, ad sales, BSR, and budget utilization.

Time window: 7-14 days.

Success condition: Sales and/or BSR improve without TACoS worsening beyond the acceptable threshold.

Failure condition: Spend rises but sales, BSR, CVR, or efficiency do not improve.

Next response: Reduce budget, narrow targeting, adjust bids, or investigate traffic quality.

### 9. Human Approval Required

For each approval item include:

- Proposed action.
- Why approval is needed.
- Risk of action.
- Risk of inaction.
- Recommended decision.

If no approval is required, say so and explain why actions are low-risk, reversible, and evidence-backed.

### 10. Missing Data / Confidence Notes

End with:

- What data was missing.
- How missing data affects confidence.
- What additional data would improve analysis.
- Which recommendations are high confidence.
- Which recommendations are hypotheses.

## Short Daily Version

When the user asks for a short daily operating plan, compress output to:

- Growth posture.
- Top 3-7 actions in priority order.
- Top protect item.
- Top scale item.
- Top fix-before-scale item.
- Budget movement.
- Approval needed.
- Monitoring trigger.
- Missing data that materially changes confidence.

## Example Output Structure

```markdown
## 1. Executive Decision Summary
- Current growth posture: Controlled Scale
- What should be done first: Protect ASIN B0XXXX from BSR decline by restoring profitable exact traffic and fixing stock risk.
- Biggest growth opportunity: Increase budget on profitable, budget-capped exact campaign for ASIN B0YYYY.
- Biggest risk: Rising spend on non-converting category traffic while BSR worsens.
- Budget movement summary: Move spend from high-ACoS discovery targets into exact winners and defensive SP.
- Overall confidence: Medium, because total sales and inventory are available but competitor rank data is missing.

## 2. Single Prioritized Action Queue
| Priority | ASIN / Campaign / Keyword | Action Type | Reason | Expected Impact | Risk | Confidence | Timing | Human Approval Required |
|---:|---|---|---|---|---|---|---|---|
| P1 | B0XXXX / Exact Winner Campaign | Increase Budget | Profitable, budget-capped 24 of 30 days, 41 orders, strong CVR, BSR improving | Up; headroom ceiling $27/day from out-of-budget hours | TACoS could rise if traffic saturates | High | Today | Yes |

## 3. Protect List
...

## 4. Growth List
...

## 5. Fix Before Scaling List
...

## 6. Budget Reallocation Plan
...

## 7. Weekly Operating Plan
...

## 8. Monitoring Rules
...

## 9. Human Approval Required
...

## 10. Missing Data / Confidence Notes
...
```
