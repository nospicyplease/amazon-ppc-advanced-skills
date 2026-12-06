# Data Privacy

This repository should be safe to browse, fork, and contribute to without exposing real Amazon account data.

## Do Not Commit Real Account Data

Do not commit:

- Real Amazon Ads exports.
- Real Business Reports.
- Real BSR or organic-rank exports tied to identifiable products.
- Customer names, account names, profile IDs, advertiser IDs, campaign IDs, ad group IDs, keyword IDs, target IDs, or SKU/FNSKU values.
- Customer data from live connections, credentials, private connection details, snapshots, changelogs, or proprietary performance data.
- Live product-intelligence results tied to real products, including BSR/category rank, stock/availability, price, estimated demand, competitor alerts, reviews, rating, or ASIN-level controls.
- Search terms that reveal confidential launch strategy, competitor strategy, or brand-sensitive information.
- Masking registries, raw-to-handle mappings, HMAC secrets or digests, raw source IDs, private execution manifests, raw API readbacks, real dry-run fixtures, or execution allowlists.

## Synthetic Fixture Rules

Use synthetic values for public fixtures:

- ASINs: `ASIN-A`, `B0EXAMPLE1`, `PARENT-ALPHA`.
- Campaigns: `SP-US-EXACT-WINNER`, `SP-DE-AUTO-DISCOVERY`.
- Profiles: `example_us`, `example_de`.
- Search terms: use generic category examples or redacted terms.
- Metrics in synthetic fixtures may be invented because the whole fixture is fake.

For private real-profile masked output, do not alter KPI values for privacy. Preserve exact metrics and mask only display-plane labels and identifiers.

## Examples And Stress Tests

Examples, evals, and stress tests must be teaching fixtures, not real account extracts. If a file looks like a CSV export, it must be synthetic and clearly safe to publish.

## Live Ads MCP

Live Ads MCP can expose live account state in real deployments. Do not paste or commit live account results unless they are anonymized. Do not include proprietary vendor or MCP server implementation details unless they are already public and intended for this repo.

## Live Writes

Only `amazon-search-term-harvest-planner` can apply changes, only the rows you approve by row ID, and only through an Amazon Ads MCP server you connect. It checks current values first and reads the result back. Every other skill only proposes changes.
