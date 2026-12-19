# Protection And Blast Radius

How `amazon-wasted-spend-triage` decides that an entity is protected, and how it checks what a negative would block before proposing it.

## Protected Entity Matching

### Brand Defense

An entity is `brand defense` when any of these is true:

- The search term or keyword contains a branded term from the user's list, after normalization (lowercase, strip punctuation, collapse spaces). Include common misspellings and spacing variants the user lists, and joined forms such as `brandname` and `brand name`.
- The product target or the search term is one of the user's own ASINs (ASIN casing ignored).
- The campaign or ad group is named or tagged as brand or defense, and its targets are branded.

Without a branded-terms list, scan for the brand name in campaign names, ad group names, and the most frequent non-generic token in converting terms. Report what you inferred and mark matches `NEEDS_DATA` until the user confirms.

Without an own-ASIN list, any ASIN-shaped term (`b0` followed by 8 alphanumerics) is unresolved: it could be own-ASIN defense, a substitute, or a competitor. Mark it `NEEDS_DATA`.

### Launch Support

An entity is `launch support` when:

- Its campaign is tagged or named as launch, or
- Its advertised ASIN has a launch date inside the launch window (default 90 days before the end of the analysis window).

Launch spend is judged against the launch objective: target keyword rank, review count, or sales velocity, with a stop-loss ACoS and a budget cap. If the objective or stop-loss is missing, add an `investigate` row asking for them; do not judge launch spend against the mature target ACoS.

Inside a launch campaign, an irrelevant term can still be cut, but the row must say `protected: yes`, `protection_reason: launch-tagged`, and that the launch owner confirms the cut.

### Strategic

`strategic` applies only when the user or the campaign structure declares the role: conquest, category defense, or deliberate discovery. Do not infer strategic intent to excuse poor performance. A declared role with no ACoS tolerance gets an `investigate` row.

## Protected-Row Rules

| Bucket | Allowed actions | Not allowed without protected flag |
|---|---|---|
| `brand defense` | `investigate`, `monitor`, `bid_down` | `negative_exact`, `negative_phrase`, `pause` |
| `launch support` | `monitor`, `investigate`, `bid_down` above stop-loss | `negative_*` or `pause`, unless the term is irrelevant and flagged |
| `strategic` | `bid_down` above tolerance, `monitor`, `investigate` | `negative_*` or `pause` before a bid-down step has been tried |

A protected cut is never `APPROVAL_READY` until the brand, launch, or campaign owner has confirmed it in the approval text.

For brand defense, high ACoS alone is not waste. The question is incrementality: would those shoppers have bought anyway through organic results? Without a holdout test or share-of-search data, say it cannot be concluded and propose `investigate`.

## Recent-Order Guard

Before any negative or pause:

1. Normalize the term or target.
2. Sum orders for that normalized value across all campaigns and ad groups in the window.
3. If the total is `>= 2`, block the negative or pause. Use `bid_down` or `monitor`.
4. If the total is exactly 1, prefer `bid_down` or `monitor` and say why.
5. Use orders, never sales revenue, as the count.

## Blast Radius For Phrase Negatives

A negative phrase blocks every query that contains the phrase's words in the same order, with other words allowed before, between, or after. Close variants such as plurals and misspellings can also be blocked.

Procedure:

1. Normalize the proposed phrase and every search term in the report for the same campaign or ad group scope.
2. List every search term that contains the phrase tokens in order. This is the blast radius.
3. For each covered term, show clicks, spend, orders, and whether it is branded, an own ASIN, or launch-tagged.
4. Block the phrase negative when any covered term:
   - has `>= 2` orders in the window, or
   - is branded or contains an own ASIN, or
   - belongs to a launch-tagged entity, or
   - is relevant to a product the account sells.
5. When blocked, propose `negative_exact` on the specific wasteful terms instead, and name the converting covered terms in the blocked-cuts section.
6. If the search term report covers less than 30 days or only part of the account, say the blast radius may be incomplete and keep the row below `APPROVAL_READY`.

Example:

```text
Proposed: negative_phrase "cheap yoga mat" in campaign SP-AUTO
Blast radius:
  cheap yoga mat           45 clicks  $49.50  0 orders
  cheap yoga mat thick     30 clicks  $33.00  3 orders   <- blocks the phrase
Decision: BLOCKED. Use negative_exact "cheap yoga mat" instead, once the exact
          term passes the click gate on its own.
```

## Negative Scope

- Ad-group scope when only one ad group spends on the term.
- Campaign scope when several ad groups in the same campaign spend on it and none of them is protected.
- Never propose an account-wide negative from this skill. If the same irrelevant term appears in many campaigns, list one row per campaign so each can be approved separately.
- Check the current negatives list for duplicates or conflicts. Without it, the row cannot be `APPROVAL_READY`.
