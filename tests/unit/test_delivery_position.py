from __future__ import annotations

import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "amazon-delivery-promise-bid-review" / "scripts" / "delivery_position.py"
DATA = ROOT / "examples" / "amazon-delivery-promise-bid-review" / "sample-data"


def run(csv_path: Path) -> dict:
    out = subprocess.run(
        [sys.executable, str(SCRIPT), "--checks", str(csv_path),
         "--window-start", "2026-10-11", "--window-end", "2026-11-09"],
        check=True, capture_output=True, text=True,
    ).stdout
    return {row["keyword"]: row for row in json.loads(out)["rows"]}


class DeliveryPositionTests(unittest.TestCase):
    def test_main_sample_matches_expected_output(self) -> None:
        rows = run(DATA / "delivery-checks.csv")
        self.assertEqual(rows["camp chair"]["position"], "advantage")
        self.assertEqual(rows["camp chair"]["change"], "stable")
        self.assertIsNone(rows["beach chair"]["position"])
        self.assertEqual(rows["beach chair"]["write_readiness_hint"], "NEEDS_DATA")
        table = rows["folding camp table"]
        self.assertEqual((table["position"], table["change"], table["change_date"]),
                         ("disadvantage", "worsened", "2026-11-03"))
        self.assertEqual(table["settled_days_after_change"], 7)
        lantern = rows["camping lantern"]
        self.assertEqual((lantern["position"], lantern["change"]), ("advantage", "improved"))
        cot = rows["camp cot"]
        self.assertEqual(cot["position"], "regional_gap")
        self.assertEqual(cot["gap_zips"], ["90001", "98101"])
        self.assertEqual(cot["change"], "stable")

    def test_edge_cases(self) -> None:
        rows = run(DATA / "edge-cases" / "delivery-checks-edge.csv")
        stove = rows["camp stove"]
        self.assertEqual(stove["position"], "level")
        self.assertFalse(stove["position_stable"])
        self.assertIsNone(stove["change_date"])
        pillow = rows["camp pillow"]
        self.assertEqual((pillow["position"], pillow["change"], pillow["side_moved"]),
                         ("advantage", "improved", "field"))
        pad = rows["sleeping pad"]
        self.assertEqual(pad["position"], "advantage")
        self.assertEqual(pad["zips_checked"], 4)
        self.assertEqual(pad["zips_slower"], 0)
        self.assertEqual(pad["rows_left_out"],
                         {"our_asin_not_found": 10, "unreadable": 1, "fewer_than_5_competitors": 1})
        mug = rows["camp mug"]
        self.assertEqual((mug["position"], mug["gap_zips"]), ("advantage", []))
        stakes = rows["tent stakes"]
        self.assertEqual((stakes["position"], stakes["change"]), ("level", "stable"))
        self.assertTrue(any("most recent check day only" in note for note in stakes["notes"]))
        towel = rows["camp towel"]
        self.assertEqual((towel["change"], towel["change_date"]), ("improved", "2026-10-27"))
        self.assertEqual(towel["settled_days_after_change"], 14)
        self.assertTrue(towel["settled_14_days"])

    def test_stale_check_blocks_bid_steps(self) -> None:
        out = subprocess.run(
            [sys.executable, str(SCRIPT), "--checks", str(DATA / "delivery-checks.csv"),
             "--window-start", "2026-10-11", "--window-end", "2026-11-09", "--review-date", "2026-12-10"],
            check=True, capture_output=True, text=True,
        ).stdout
        rows = json.loads(out)["rows"]
        self.assertTrue(all(row["bid_steps_allowed_by_freshness"] is False for row in rows))


if __name__ == "__main__":
    unittest.main()
