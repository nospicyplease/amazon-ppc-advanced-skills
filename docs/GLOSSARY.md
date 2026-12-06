# Glossary

## Codex Skill

A folder with a `SKILL.md` file that gives Codex specialized instructions for a task. In this repo, each top-level skill folder teaches an Amazon PPC workflow.

## Claude Skill

A skill folder uploaded to Claude so Claude can use the instructions in `SKILL.md`. Upload one skill folder at a time, not the whole repository.

## MCP

Model Context Protocol. MCP lets an AI assistant use approved external context and action capabilities through a structured interface.

## Live Ads MCP

Shorthand used in this repo for any MCP server or connector, from any source, that exposes Amazon Ads reads and, where supported, product intelligence, optimization snapshots, live-state checks, guarded writes, and readback. It is optional; the open-source skills also work with static exports.

## Standalone Mode

Using a skill with user-provided exports, pasted data, screenshots, or summaries instead of Live Ads MCP reads. The skill should lower confidence when live state, product context, exact IDs, or recent changes are missing.

## Live Ads MCP Mode

Using the live review skill when Live Ads MCP is available for live Ads state, product-ad/ASIN mapping, product intelligence, recent-change context, preflight, readback, and guarded execution.

## Review Mode

The job selected inside `amazon-ads-live-review`: Live Optimization Review, Product-Aware Growth Review, Preflight / Approval Readiness Review, or Post-Change Readback / Monitoring Review.

## Product Intelligence

Product-level context that changes PPC decisions, such as ASIN/SKU mapping, inventory or availability, Featured Offer / Buy Box, price, reviews, rating, category rank/BSR movement, estimated demand, competitor changes, seasonal context, and margin or target ACoS when available.

## Recent-Change Context

Context from the live connection or the user about prior optimization sessions, snapshots, changelogs, entity history, pending evaluations, cooldowns, and recent live drift. It helps avoid repeating actions that are already under evaluation or recently failed.

## Preflight

A live check immediately before a proposed write. It verifies exact entity IDs, current values, profile/account, eligibility, and safety blockers.

## Readback

A live check after an approved write to confirm what actually changed.

## T-1

The latest fully completed reporting day. Use T-1 when same-day Amazon Ads or retail data may be incomplete. T-1 is complete for clicks, impressions, and spend, but not yet for ad-attributed orders and sales.

## Settled Data (T-3)

Ad-attributed orders and sales are credited to the click date and keep arriving for days after it (7-day attribution for Sponsored Products sellers, 14 days for Sponsored Brands and Display). Windows that judge orders, sales, ACoS, or ROAS should end at T-3 or earlier. Comparing unsettled recent days with settled older days always shows a false drop.

## BSR

Best Seller Rank. Lower is better. BSR is category-relative and should be treated as a velocity signal, not proof that ads caused organic growth.

## TACoS

Total Advertising Cost of Sales: ad spend divided by total sales. It requires total sales for the same product/account scope and date window.

## Featured Offer / Buy Box

The offer Amazon features for purchase. If a product loses Featured Offer / Buy Box, ad traffic may stop converting or become unsafe to scale.

## Action Gate

A safety check that decides whether a recommendation is action-safe, directional, or not actionable.

## Watchlist

A finding that is worth monitoring but not ready for execution because evidence is thin, data is missing, or risk is high.

## Approval Packet

The list of proposed changes a skill hands to a person for review. Each row names the exact entity, the current value, and the proposed value. Nothing in it is applied until the person approves it.

## Approval-Gated Action

A proposed live change that requires human approval before execution.

## Exact Entity ID

The stable Amazon Ads identifier for a campaign, ad group, keyword, target, or negative. Names alone are not enough for live writes.
