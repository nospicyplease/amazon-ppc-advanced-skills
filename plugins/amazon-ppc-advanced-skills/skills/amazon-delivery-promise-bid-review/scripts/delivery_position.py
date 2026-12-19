#!/usr/bin/env python3
"""Compute delivery positions for amazon-delivery-promise-bid-review.

Reads delivery-promise checks (one row per ASIN, keyword, ZIP code, and check
day) and prints, per ASIN and keyword, the figures the skill's rules need:
coverage, per-ZIP status, position, change, change date, and settled days.

It does the arithmetic only. It does not read the ad report, size bid steps,
or decide anything about roles, budgets, or inventory. Standard library only.

Usage:
  python3 delivery_position.py --checks delivery-checks.csv \
      --window-start 2026-10-11 --window-end 2026-11-09 [--review-date 2026-11-12]

Required columns: check_date, zip, keyword, asin, field_median_days,
competitors_read, and either our_days or our_delivery_date.
Optional columns: region (needed for the 3-regions gate), our_found
(yes/no, default yes), promise_scope (search or product_page).
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from statistics import median

FASTER_GAP = 2          # gap_days >= 2 is faster, <= -2 is slower
CHANGE_DAYS = 2         # our median moved by 2 or more
SPREAD_DAYS = 3         # slowest ZIP 3 or more days behind our median
MIN_ZIPS = 3
MIN_REGIONS = 3
MIN_COMPETITORS = 5
MIN_LATEST_DAYS = 2
LATEST_SPAN_DAYS = 7    # the 7 days ending on the most recent check day
MAX_CHECK_AGE_DAYS = 3
SETTLED_DAYS = 14


def num(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def clean(value):
    """Whole numbers print as integers."""
    if value is None:
        return None
    return int(value) if float(value).is_integer() else round(float(value), 1)


def parse_date(value):
    try:
        return date.fromisoformat((value or "").strip())
    except ValueError:
        return None


def zip_status(gap):
    if gap >= FASTER_GAP:
        return "faster"
    if gap <= -FASTER_GAP:
        return "slower"
    return "level"


def majority(statuses):
    """Status on the majority of days; a tie is level."""
    counts = Counter(statuses).most_common()
    if len(counts) > 1 and counts[0][1] == counts[1][1]:
        return "level"
    return counts[0][0]


def classify(zips):
    """zips: {zip: {"our": days, "status": faster|level|slower}} -> position, gap ZIPs."""
    our_median = median(z["our"] for z in zips.values())
    gap_zips = sorted(
        z for z, v in zips.items()
        if v["our"] - our_median >= SPREAD_DAYS and v["status"] != "faster"
    )
    statuses = Counter(v["status"] for v in zips.values())
    total = len(zips)
    if gap_zips:
        return "regional_gap", gap_zips
    if statuses["faster"] * 3 >= total * 2 and statuses["slower"] == 0:
        return "advantage", []
    if statuses["slower"] * 3 >= total * 2:
        return "disadvantage", []
    return "level", []


def summarize(day_rows, days):
    """Per-ZIP medians and status over the given check days."""
    zips = {}
    for zip_code in sorted({r["zip"] for d in days for r in day_rows[d]}):
        rows = [r for d in days for r in day_rows[d] if r["zip"] == zip_code]
        zips[zip_code] = {
            "our": median(r["our"] for r in rows),
            "field": median(r["field"] for r in rows),
            "status": majority([zip_status(r["field"] - r["our"]) for r in rows]),
            "region": rows[0]["region"],
        }
    return zips


def review(rows, window_start, window_end, review_date):
    out = {"notes": []}
    dropped = Counter()
    day_rows = defaultdict(list)
    for r in rows:
        day = parse_date(r.get("check_date"))
        field = num(r.get("field_median_days"))
        our = num(r.get("our_days"))
        if our is None and day and parse_date(r.get("our_delivery_date")):
            our = (parse_date(r.get("our_delivery_date")) - day).days
        if (r.get("our_found") or "yes").strip().lower() not in ("yes", "true", "1"):
            dropped["our_asin_not_found"] += 1
        elif day is None or our is None or field is None:
            dropped["unreadable"] += 1
        elif (num(r.get("competitors_read")) or 0) < MIN_COMPETITORS:
            dropped["fewer_than_5_competitors"] += 1
        else:
            day_rows[day].append({
                "zip": r["zip"].strip(), "region": (r.get("region") or "").strip(),
                "our": our, "field": field, "comp": num(r.get("competitors_read")),
                "scope": (r.get("promise_scope") or "search").strip(),
            })
    out["rows_left_out"] = dict(dropped)
    if not day_rows:
        out.update(position=None, write_readiness_hint="NEEDS_DATA")
        out["notes"].append("No usable check rows.")
        return out

    all_days = sorted(day_rows)
    most_recent = all_days[-1]
    latest = [d for d in all_days if d > most_recent - timedelta(days=LATEST_SPAN_DAYS)]
    earlier = [d for d in all_days if d < latest[0] and d >= window_start]

    day_median = {d: median(r["our"] for r in day_rows[d]) for d in all_days}
    # Split at a shift inside the latest days when the new level holds on two check days.
    shifts = [i for i in range(1, len(latest))
              if abs(day_median[latest[i]] - day_median[latest[i - 1]]) >= CHANGE_DAYS]
    last_day_only = False
    if shifts:
        if len(latest) - shifts[-1] >= 2:
            earlier = earlier + latest[:shifts[-1]]
            latest = latest[shifts[-1]:]
            out["notes"].append("Latest checks split at a shift on %s." % latest[0])
        else:
            last_day_only = True
            out["notes"].append(
                "Promise moved on the most recent check day only (%s); not confirmed by a second day."
                % latest[-1])

    zips = summarize(day_rows, latest)
    regions = {v["region"] for v in zips.values() if v["region"]}
    age = (review_date - most_recent).days
    out.update(
        latest_check_days=[str(d) for d in latest],
        earlier_check_days=[str(d) for d in earlier],
        zips_checked=len(zips), regions_checked=len(regions),
        most_recent_check=str(most_recent), most_recent_check_age_days=age,
        bid_steps_allowed_by_freshness=age <= MAX_CHECK_AGE_DAYS,
        per_zip={z: {"our_days": clean(v["our"]), "field_median_days": clean(v["field"]),
                     "gap_days": clean(v["field"] - v["our"]), "status": v["status"],
                     "region": v["region"]} for z, v in zips.items()},
    )
    if any(r["scope"] == "product_page" for d in latest for r in day_rows[d]):
        out["notes"].append("Some promises were read from the product page.")
    if age > MAX_CHECK_AGE_DAYS:
        out["notes"].append("Most recent check is %d days older than the review date; ask for a fresh check before any bid step." % age)

    missing = []
    if len(zips) < MIN_ZIPS:
        missing.append("fewer than 3 ZIP codes")
    if len(regions) < MIN_REGIONS:
        missing.append("fewer than 3 regions")
    if len(latest) < MIN_LATEST_DAYS:
        missing.append("fewer than 2 latest check days")
    if missing:
        out.update(position=None, write_readiness_hint="NEEDS_DATA", coverage_missing=missing)
        return out

    position, gap_zips = classify(zips)
    our_median = median(v["our"] for v in zips.values())
    slowest_days = max(v["our"] for v in zips.values())
    slowest = sorted(z for z, v in zips.items() if v["our"] == slowest_days)
    field_rows = [r["field"] for d in latest for r in day_rows[d]]
    statuses = Counter(v["status"] for v in zips.values())

    per_day = Counter()
    for d in latest:
        day_zips = summarize(day_rows, [d])
        if len(day_zips) >= MIN_ZIPS:
            per_day[classify(day_zips)[0]] += 1
    stable_position = per_day[position] * 2 > sum(per_day.values()) if per_day else False
    if not stable_position:
        out["notes"].append("Position is not the same on the majority of latest check days: hold, labelled unstable. Per day: %s." % dict(per_day))

    out.update(
        position=position, position_stable=stable_position,
        our_median_days=clean(our_median),
        field_median_days=clean(median(v["field"] for v in zips.values())),
        field_median_low=clean(min(field_rows)), field_median_high=clean(max(field_rows)),
        zips_faster=statuses["faster"], zips_level=statuses["level"], zips_slower=statuses["slower"],
        slowest_zip=slowest if slowest_days > our_median else [],
        slowest_zip_days=clean(slowest_days), regional_spread=clean(slowest_days - our_median),
        gap_zips=gap_zips, competitors_read_min=clean(min(r["comp"] for d in latest for r in day_rows[d])), gap_status="open" if gap_zips else "n/a",
    )

    if not gap_zips and slowest_days - our_median >= SPREAD_DAYS:
        out["notes"].append("Delivery is uneven but ahead of the field in every slow ZIP code; not a regional gap.")

    if not earlier:
        out.update(change="unknown", change_date=None, settled_days_after_change=None)
        return out

    earlier_zips = summarize(day_rows, earlier)
    earlier_median = median(v["our"] for v in earlier_zips.values())
    field_median = median(v["field"] for v in zips.values())
    earlier_field = median(v["field"] for v in earlier_zips.values())
    change_days = earlier_median - our_median
    series, level, side = day_median, our_median, "ours"
    if abs(change_days) < CHANGE_DAYS:
        # Our promise held. A move in the field changes the gap the same way.
        gap_change = (field_median - our_median) - (earlier_field - earlier_median)
        if abs(gap_change) >= CHANGE_DAYS:
            change_days, side = gap_change, "field"
            series = {d: median(r["field"] for r in day_rows[d]) for d in all_days}
            level = median(series[d] for d in latest)
            out["notes"].append("Our promise held; the field moved from %s to %s days. Say that the field moved."
                                % (clean(earlier_field), clean(field_median)))
    change = "improved" if change_days >= CHANGE_DAYS else "worsened" if change_days <= -CHANGE_DAYS else "stable"
    out.update(earlier_median_days=clean(earlier_median), earlier_field_median_days=clean(earlier_field),
               change=change, change_days=clean(change_days), side_moved=side if change != "stable" else "n/a")

    if change == "stable":
        out.update(change_date=None, settled_days_after_change=None)
        return out
    if last_day_only or not stable_position:
        out.update(change_date=None, settled_days_after_change=None)
        out["notes"].append("The promise is still moving, so there is no change date yet: hold and re-check.")
        return out

    # Change date: the first check day from which every later day stays at the new level.
    timeline = earlier + latest
    first_new = len(timeline) - 1
    while first_new > 0 and abs(series[timeline[first_new - 1]] - level) < CHANGE_DAYS:
        first_new -= 1
    change_date = timeline[first_new]
    settled = (window_end - change_date).days + 1 if change_date <= window_end else 0
    out.update(
        change_date=str(change_date),
        last_check_at_old_level=str(timeline[first_new - 1]) if first_new > 0 else None,
        change_date_inside_ad_window=window_start <= change_date <= window_end,
        settled_days_after_change=settled,
        settled_14_days=settled >= SETTLED_DAYS,
    )
    return out


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--checks", required=True, help="CSV of delivery-promise checks")
    parser.add_argument("--window-start", required=True, type=date.fromisoformat, help="first day of the ad window")
    parser.add_argument("--window-end", required=True, type=date.fromisoformat, help="last day of the ad window (T-3)")
    parser.add_argument("--review-date", type=date.fromisoformat,
                        help="day the ad report was pulled (default: window end + 3 days)")
    args = parser.parse_args(argv)
    review_date = args.review_date or args.window_end + timedelta(days=3)

    groups = defaultdict(list)
    with open(args.checks, newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            groups[((row.get("asin") or "").strip(), (row.get("keyword") or "").strip())].append(row)

    result = []
    for (asin, keyword), rows in sorted(groups.items()):
        entry = {"asin": asin, "keyword": keyword}
        entry.update(review(rows, args.window_start, args.window_end, review_date))
        result.append(entry)
    json.dump({"ad_window": [str(args.window_start), str(args.window_end)],
               "review_date": str(review_date), "rows": result}, sys.stdout, indent=2)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
