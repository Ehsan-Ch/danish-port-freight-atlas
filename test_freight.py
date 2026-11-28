import unittest
from freight import ROOT, TOTAL, annual, experiment, summarize
from build import render


class FreightTests(unittest.TestCase):
    def test_incomplete_year_is_missing_and_reported_zero_is_retained(self):
        cube = {(p, g, f"2025K{i}"): value for p, g, value in
                [("a", "100", 3), ("a", "970", 0), ("b", "100", 0),
                 ("b", "970", 1), (TOTAL, "970", 9)]
                for i in range(1, 5)}
        result = summarize(cube, {"a": "Port A", "b": "Port B"}, "970", 2025)
        self.assertEqual((result["official"], result["complete"], result["missing"]), (36, 1, 1))
        self.assertEqual([r["value"] for r in result["rows"]], [0, None])
        cube[("a", "100", "2025K3")] = None
        self.assertIsNone(annual(cube, "a", "100", 2025))

    def test_totals_exclude_aggregate_and_concentration_is_bounded(self):
        report = experiment()
        for series in report["series"].values():
            for result in series.values():
                self.assertEqual(result["complete"] + result["missing"], len(report["ports"]))
                self.assertNotIn(TOTAL, [r["code"] for r in result["rows"]])
                self.assertEqual(result["named"], sum(r["value"] or 0 for r in result["rows"]))
                self.assertLessEqual(result["top3"], 100)

    def test_report_reproduces(self):
        self.assertEqual((ROOT/"index.html").read_text(encoding="utf-8"), render())
