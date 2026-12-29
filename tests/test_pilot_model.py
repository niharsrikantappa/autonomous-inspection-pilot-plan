#!/usr/bin/env python3
"""Tests for the pilot economics model. Run: python3 -m unittest discover -s tests -v"""
import sys
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import pilot_model as pm


class ScenarioTests(unittest.TestCase):
    def test_base_case_headline_numbers(self):
        r = pm.evaluate(pm.base_scenario())
        self.assertAlmostEqual(r["completed_inspections"], 3430.17, places=1)
        self.assertAlmostEqual(r["pilot_net"], -61693.22, places=1)
        self.assertAlmostEqual(r["annual_net"], 65856.0, places=1)
        self.assertAlmostEqual(r["run_rate_cost_per_completed"], 10.69, places=2)
        self.assertAlmostEqual(r["mature_operator_minutes_per_completed"], 1.18, places=2)

    def test_scenario_ordering(self):
        cons = pm.evaluate(pm.conservative_scenario())
        base = pm.evaluate(pm.base_scenario())
        up = pm.evaluate(pm.upside_scenario())
        self.assertLess(cons["annual_net"], base["annual_net"])
        self.assertLess(base["annual_net"], up["annual_net"])
        self.assertLess(cons["completed_inspections"], base["completed_inspections"])
        self.assertLess(base["completed_inspections"], up["completed_inspections"])
        self.assertGreater(cons["run_rate_cost_per_completed"],
                           base["run_rate_cost_per_completed"])
        self.assertGreater(base["run_rate_cost_per_completed"],
                           up["run_rate_cost_per_completed"])

    def test_pilot_is_learning_investment_run_rate_decides(self):
        for factory in pm.SCENARIOS.values():
            r = pm.evaluate(factory())
            self.assertLess(r["pilot_net"], 0)  # one-time cost dominates 90 days
            self.assertGreater(r["pilot_cost_per_completed"],
                               r["run_rate_cost_per_completed"])

    def test_rates_within_bounds(self):
        for factory in pm.SCENARIOS.values():
            r = pm.evaluate(factory())
            for key in ("completion_rate", "sla_rate", "mature_completion_rate",
                        "mature_sla_rate"):
                self.assertGreaterEqual(r[key], 0.0)
                self.assertLessEqual(r[key], 1.0)
            self.assertLessEqual(r["sla_rate"], r["completion_rate"])
            self.assertLessEqual(r["completed_inspections"],
                                 r["scheduled_inspections"])

    def test_invalid_scenario_rejected(self):
        bad = replace(pm.base_scenario(),
                      sla_rate={"supervised": 0.99, "routine": 0.87,
                                "limited_unattended": 0.927})
        with self.assertRaises(ValueError):
            pm.evaluate(bad)
        with self.assertRaises(ValueError):
            pm.evaluate(replace(pm.base_scenario(), robots=0))


class BreakEvenTests(unittest.TestCase):
    def test_run_rate_break_even_value(self):
        scn = pm.base_scenario()
        r = pm.evaluate(scn)
        at_break_even = pm.evaluate(
            replace(scn, value_per_completed=r["run_rate_break_even_value_per_completed"]))
        self.assertAlmostEqual(at_break_even["annual_net"], 0.0, places=4)

    def test_break_even_demand(self):
        scn = pm.base_scenario()
        r = pm.evaluate(scn)
        demand = dict(scn.demand_per_day)
        demand["limited_unattended"] = r["run_rate_break_even_demand_per_day"]
        at_break_even = pm.evaluate(replace(scn, demand_per_day=demand))
        self.assertAlmostEqual(at_break_even["annual_net"], 0.0, places=3)

    def test_payback_consistency(self):
        r = pm.evaluate(pm.base_scenario())
        self.assertAlmostEqual(
            r["payback_months_after_expansion"],
            -r["pilot_net"] / (r["annual_net"] / 12.0), places=6)
        cons = pm.evaluate(pm.conservative_scenario())
        self.assertIsNone(cons["payback_months_after_expansion"])


class MonteCarloTests(unittest.TestCase):
    def test_reproducible_with_seed(self):
        a = pm.monte_carlo(n=300, seed=42)
        b = pm.monte_carlo(n=300, seed=42)
        self.assertEqual(a["joint_gate_pass_probability"],
                         b["joint_gate_pass_probability"])
        self.assertEqual(a["summary"]["annual_net"]["p50"],
                         b["summary"]["annual_net"]["p50"])

    def test_probabilities_bounded_and_joint_below_marginals(self):
        mc = pm.monte_carlo(n=500, seed=7)
        for p in mc["gate_pass_probability"].values():
            self.assertGreaterEqual(p, 0.0)
            self.assertLessEqual(p, 1.0)
        self.assertLessEqual(mc["joint_gate_pass_probability"],
                             min(mc["gate_pass_probability"].values()))
        self.assertGreaterEqual(mc["annual_net_positive_probability"], 0.0)
        self.assertLessEqual(mc["annual_net_positive_probability"], 1.0)

    def test_quantiles_ordered(self):
        mc = pm.monte_carlo(n=500, seed=7)
        for summary in mc["summary"].values():
            self.assertLessEqual(summary["p10"], summary["p50"])
            self.assertLessEqual(summary["p50"], summary["p90"])


class SensitivityTests(unittest.TestCase):
    def test_tornado_sorted_and_brackets_base(self):
        rows = pm.sensitivity()
        swings = [r["swing"] for r in rows]
        self.assertEqual(swings, sorted(swings, reverse=True))
        for r in rows:
            self.assertLessEqual(r["downside_annual_net"], r["base_annual_net"])
            self.assertGreaterEqual(r["upside_annual_net"], r["base_annual_net"])
        self.assertEqual(rows[0]["driver"], "Value per completed inspection")


class StatisticalReadinessTests(unittest.TestCase):
    def test_precision_sample_sizes(self):
        self.assertEqual(pm.n_for_proportion_precision(0.987, 0.010), 493)
        self.assertEqual(pm.n_for_proportion_precision(0.927, 0.020), 650)
        self.assertEqual(pm.n_for_rate_relative_precision(0.121, 0.20), 794)
        self.assertEqual(pm.n_to_detect_drop(0.980, 0.950), 191)

    def test_tighter_precision_needs_more_tasks(self):
        self.assertGreater(pm.n_for_proportion_precision(0.987, 0.005),
                           pm.n_for_proportion_precision(0.987, 0.010))
        self.assertGreater(pm.n_for_rate_relative_precision(0.121, 0.20),
                           pm.n_for_rate_relative_precision(0.121, 0.30))

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            pm.n_for_proportion_precision(1.5, 0.01)
        with self.assertRaises(ValueError):
            pm.n_for_rate_relative_precision(0.0, 0.2)
        with self.assertRaises(ValueError):
            pm.n_to_detect_drop(0.95, 0.98)


if __name__ == "__main__":
    unittest.main()
