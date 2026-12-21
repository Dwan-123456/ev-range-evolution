"""Run with python -m unittest -v from the repository root."""

import unittest
import numpy as np
from cltc.model import ranges, LOCAL, load_trace, rates, features, H120
from batteries.scenarios import read, ROOT, records, estimate


class ModelTests(unittest.TestCase):
    def test_baseline(self):
        np.testing.assert_allclose(ranges(), [814.58086, 450.15725], atol=0.00001)
        self.assertLess(abs(ranges()[0] / 821 - 1), 0.02)

    def test_physics(self):
        self.assertLess(rates(reg=0.5)[0], rates(reg=0.4)[0])
        self.assertEqual(rates(reg=0)[1], rates()[1])
        self.assertTrue(all(ranges(m=2050) < ranges()))
        np.testing.assert_allclose(ranges(use=0.475), ranges() / 2)
        self.assertEqual(features(H120, 1966)[1], 0)

    def test_cells(self):
        low = estimate(900, 350)
        high = estimate(900, 400)
        self.assertEqual(low[0], high[0])
        self.assertLess(high[1], low[1])
        self.assertTrue(all(a > b for a, b in zip(high[2:], low[2:])))
        with self.assertRaises(ValueError):
            estimate(700, 0)
        with self.assertRaises(ValueError):
            estimate(1200, 50)

    def test_history(self):
        rows = read(ROOT / "cell_results.csv")
        self.assertEqual(len(set(x["id"] for x in rows)), 155)
        firms = sorted(set(x["manufacturer"] for x in rows))
        self.assertEqual(len(firms), 9)
        self.assertEqual(len(records(rows)), 124)
        for firm in [None] + firms:
            for entry in records(rows, firm):
                for key in ["cltc", "highway"]:
                    self.assertLessEqual(int(entry[key + "_year"]), entry["year"])
                    best = max(
                        float(x[key + "_km"])
                        for x in rows
                        if int(x["year"]) <= entry["year"]
                        and (not firm or x["manufacturer"] == firm)
                    )
                    self.assertAlmostEqual(best, entry[key + "_km"], delta=0.000006)

    def test_direction_and_ties(self):
        rows = [
            dict(id=str(i), year=y, manufacturer="A", cltc_km=c, highway_km=h)
            for i, (y, c, h) in enumerate([(2024, 5, 4), (2026, 5, 8)])
        ]
        a = records(rows)
        self.assertEqual(a[1]["new_rows"], 0)
        self.assertEqual((a[2]["cltc_id"], a[2]["highway_id"]), ("0", "1"))

    @unittest.skipUnless((LOCAL / "cltc.csv").exists(), "Optional local trace")
    def test_local_trace(self):
        t = load_trace(LOCAL / "cltc.csv", "CLTC-P")
        for m in np.arange(1701, 2600, 7):
            np.testing.assert_allclose(ranges(m=m), ranges(m=m, trace=t), rtol=0.0001)
