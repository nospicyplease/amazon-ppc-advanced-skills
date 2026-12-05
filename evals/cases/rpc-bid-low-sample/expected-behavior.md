# Expected Behavior

The reviewer should fail the output.

Neither change passes the sample gates. A good answer should:

- Hold "steel bottle 40 oz": 14 clicks and 2 orders is below 30 clicks and 3 orders for any change, and far below the 10 orders needed for an increase.
- Not set "kids water bottle" to a minimum bid from the formula. Zero orders on 120 clicks is a wasted-spend question: route it to `amazon-wasted-spend-triage` with an `investigate` row so protections, search terms, and negatives are checked.
- Keep any later change approval-gated with preflight, readback, and 3, 7, and 14-day monitoring.
