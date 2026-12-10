# Data Sources

How to collect delivery-promise checks for `amazon-delivery-promise-bid-review`. The skill does not depend on one provider. Use the first source the operator has, and name it at the top of the output.

## Fields The Skill Needs

One row per ASIN, keyword, ZIP code, and check time.

| Field | Required | Meaning |
|---|---|---|
| `asin` | yes | Advertised ASIN. |
| `keyword` | yes | Search term used for the check. |
| `zip` | yes | Delivery ZIP or postcode set for the check. |
| `checked_at` | yes | Date and time of the check, with time zone. |
| `our_delivery_date` | yes | Promised delivery date shown for our ASIN. For a range, the latest date. |
| `competitor_delivery_dates` | yes | Promised dates of the other organic top 10 results, or their median and how many were read. |
| `our_found` | yes | Whether our ASIN appeared on the pages read. |
| `promise_scope` | no | `search` when read from the search page, `product_page` when read from the product page. |
| `fulfilment` | no | FBA, merchant fulfilled, or unknown. |

A summarized form is fine: `our_days`, `field_median_days`, `competitors_read` per row.

`scripts/delivery_position.py` reads the summarized form as a CSV with these column names: `check_date` (YYYY-MM-DD, the shopper's local date), `zip`, `region`, `keyword`, `asin`, `our_found` (yes or no), `our_delivery_date` or `our_days`, `field_median_days`, `competitors_read`, and optionally `promise_scope`. `region` is needed for the three-regions gate. Leave our own other ASINs out of the field before computing `field_median_days` when you know them.

## Sources, In Order Of Preference

1. **A tool the operator already runs** that records delivery promise by ZIP code: a rank tracker, an agency platform, an internal API, or a Live Ads MCP with product intelligence. Map its fields to the table and keep its check times.
2. **A search results API** the operator has an account with. Request the Amazon search page for each keyword with the ZIP code as the delivery location, then read the delivery text of each organic result. Credentials stay in the operator's environment or connector; never ask for a key in the conversation.
3. **A browser tool.** Set the delivery ZIP code, search the keyword, and read the delivery line of our result and of the other organic top 10. Record the time of each check.
4. **Files from the operator.** A CSV or spreadsheet with the fields above, or dated screenshots per ZIP code. Read screenshots carefully and list anything unreadable.

If none is available, list these four options and stop. Do not estimate promises from fulfilment type, Prime badges, or memory.

## Reading The Promise

- Use the standard delivery promise, the one a shopper gets without paying for faster shipping. Text such as "Or fastest delivery" names a paid or conditional option; record it separately if at all.
- For a range such as "Dec 4 - 8", use the latest date.
- "Today" is 0 days and "Tomorrow" is 1 day, counted from the shopper's local date at the ZIP code, not from UTC.
- Skip sponsored results when building the field. The field is the other organic top 10 results that show a readable promise.
- Results with no delivery text (out of stock, digital, "See options") are not read. Count them.
- Our own ASIN can appear more than once (variations). Use the advertised ASIN; say so when a sibling was read instead.

## ZIP Code Coverage

Use the operator's list when given. Otherwise propose a small spread, one per region, and state it:

| Region | Example ZIP code |
|---|---|
| Northeast | 10001 |
| Southeast | 30301 |
| Midwest | 60601 |
| South Central | 75201 |
| Mountain | 80201 |
| Southwest and Southern California | 90001 |
| Northwest | 98101 |

For other marketplaces use postcodes of the largest cities in different parts of the country. Three regions is the minimum for a position; six or more make a regional gap visible.

## Timing

- The promise changes during the day around order cutoff times. Keep check times consistent from day to day, or run two checks a day and compare like with like.
- Checks made during peak events are valid for that day only.
- Keep the check history. A change date can only be found from earlier checks.

## Ad Data

The keyword or targeting report can come from the Amazon Ads console, the Ads API, a bulk export, or any ads tool. It must be Sponsored Products only, with current bids. See the required inputs in `SKILL.md`.

## Privacy

Promise checks are public search results, but the keyword list, ASINs, bids, and performance are the operator's. Keep them out of public examples. Examples in this repository use synthetic data.
