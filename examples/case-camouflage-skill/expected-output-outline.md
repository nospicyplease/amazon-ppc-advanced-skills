# Expected Output Outline

1. Scope and mode: read-only masked optimization output.
2. Data coverage: synthetic records loaded, registry coverage counts only.
3. Diagnostics: campaign/profile masked handles with exact spend, sales, orders, clicks, and impressions.
4. Approval packet: masked watch/hold rows. Thresholds block bid, budget, and negative actions on this data: the zero-order target has 31 clicks against a 43-click gate, and a budget increase needs 20 campaign orders while the campaigns have 5 and 3.
5. Execution gate: no direct Amazon Ads writes; private manifest is separate and ignored.
6. Readback plan: what to read back after an approved change, using masked handles only. The fixture has no readback data, so no readback results are shown.
7. Leakage scan: public output passed.
8. Production readiness: not claimed unless synthetic tests, leakage tests, and real-profile dry-runs pass.
