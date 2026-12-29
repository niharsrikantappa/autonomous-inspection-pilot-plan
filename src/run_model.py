#!/usr/bin/env python3
"""Regenerate pilot model outputs, visuals, and dashboard.

Usage:
    python3 src/run_model.py            # full run (4,000 Monte Carlo draws)
    python3 src/run_model.py --quick    # 500 draws, smoke run

Outputs:
    results/model/summary.json
    results/model/scenarios.csv
    results/model/sensitivity.csv
    results/model/statistical-readiness.csv
    media/v2/*.png
    dashboard.html
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
import time
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import pilot_model as pm
import visuals


def _flat(result: dict) -> dict:
    return {k: v for k, v in result.items() if not isinstance(v, dict)}


def write_csv(path: Path, rows: list) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = list(rows[0].keys())
    with path.open("w", newline="") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def money(v: float) -> str:
    sign = "-" if v < 0 else ""
    return f"{sign}${abs(v):,.0f}"


def dashboard_html(results: dict, mc: dict, sens: list, stats: list) -> str:
    base = results["base"]
    gate_labels = {
        "mature_completion_rate": "Completion >= 98%",
        "mature_sla_rate": "On-time SLA >= 90%",
        "mature_interventions_per_task": "Interventions/task <= 0.15",
        "mature_operator_minutes_per_completed": "Operator min/completed <= 1.5",
        "run_rate_cost_per_completed": "Run-rate cost/completed <= $12",
        "findings_acted_rate": "Findings acted on >= 50%",
    }
    cards = [
        ("Mature completion", f"{base['mature_completion_rate']:.1%}", "Gate >= 98%"),
        ("Mature on-time SLA", f"{base['mature_sla_rate']:.1%}", "Gate >= 90%"),
        ("Interventions / task", f"{base['mature_interventions_per_task']:.3f}", "Gate <= 0.150"),
        ("Operator min / completed", f"{base['mature_operator_minutes_per_completed']:.2f}", "Gate <= 1.50"),
        ("Run-rate cost / completed", f"${base['run_rate_cost_per_completed']:.2f}", "Gate <= $12.00"),
        ("All gates pass (MC)", f"{mc['joint_gate_pass_probability']:.1%}",
         f"n={mc['n']:,} draws"),
    ]
    card_html = "".join(
        f'<div class="card"><div class="label">{label}</div>'
        f'<div class="value">{value}</div><div class="gate">{gate}</div></div>'
        for label, value, gate in cards)
    scenario_rows = "".join(
        "<tr><td>{}</td><td>{:,.0f}</td><td>{}</td><td>${:.2f}</td>"
        "<td>{}</td><td>${:.2f}</td><td>{}</td></tr>".format(
            name.capitalize(), r["completed_inspections"], money(r["pilot_net"]),
            r["pilot_cost_per_completed"], money(r["annual_net"]),
            r["run_rate_cost_per_completed"],
            "n/a" if r["payback_months_after_expansion"] is None
            else f"{r['payback_months_after_expansion']:.1f} mo")
        for name, r in results.items())
    gate_rows = "".join(
        f'<tr><td>{gate_labels[k]}</td><td class="barcell">'
        f'<div class="bar"><span style="width:{v*100:.1f}%"></span></div></td>'
        f"<td>{v:.1%}</td></tr>"
        for k, v in sorted(mc["gate_pass_probability"].items(),
                           key=lambda kv: kv[1], reverse=True))
    sens_rows = "".join(
        f"<tr><td>{r['driver']}</td><td>{money(r['downside_annual_net'])}</td>"
        f"<td>{money(r['upside_annual_net'])}</td><td>{money(r['swing'])}</td></tr>"
        for r in sens)
    stats_rows = "".join(
        f"<tr><td>{r['metric']}</td><td>{r['precision_target']}</td>"
        f"<td>{r['tasks_required']:,}</td><td>{r['purpose']}</td></tr>"
        for r in stats)
    mc_rows = "".join(
        f"<tr><td>{label}</td><td>{fmt(s['p10'])}</td><td>{fmt(s['p50'])}</td>"
        f"<td>{fmt(s['p90'])}</td></tr>"
        for label, key, fmt in [
            ("Completed inspections (90 days)", "completed_inspections",
             lambda v: f"{v:,.0f}"),
            ("Pilot net", "pilot_net", money),
            ("Expansion annual net", "annual_net", money),
            ("Run-rate cost / completed", "run_rate_cost_per_completed",
             lambda v: f"${v:.2f}"),
            ("Operator FTE burden (pilot)", "operator_fte", lambda v: f"{v:.2f}"),
        ]
        for s in [mc["summary"][key]])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>90-Day Autonomous Inspection Pilot Dashboard</title>
<style>
body{{font-family:-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;margin:0;background:#f1f5f9;color:#1f2937}}
header{{background:#17365d;color:#fff;padding:28px 36px}}
header h1{{margin:0 0 6px;font-size:26px}} header p{{margin:0;color:#d7e6f2;max-width:900px;line-height:1.5}}
main{{max-width:1180px;margin:0 auto;padding:28px 20px 48px}}
.cards{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:14px;margin-bottom:26px}}
.card{{background:#fff;border:1px solid #dbe4ee;border-top:5px solid #0f766e;border-radius:10px;padding:16px;text-align:center}}
.label{{font-size:12px;font-weight:700;letter-spacing:.06em;color:#475569;text-transform:uppercase}}
.value{{font-size:30px;font-weight:800;color:#17365d;margin:8px 0 2px}}
.gate{{font-size:13px;color:#64748b}}
section{{background:#fff;border:1px solid #dbe4ee;border-radius:10px;padding:22px 26px;margin-bottom:22px}}
h2{{color:#17365d;margin:0 0 6px;font-size:20px}} .note{{color:#64748b;font-size:14px;line-height:1.55;margin:0 0 14px}}
table{{width:100%;border-collapse:collapse;font-size:14.5px}}
th,td{{text-align:left;padding:9px 10px;border-bottom:1px solid #e2e8f0}}
th{{color:#17365d}} td:nth-child(n+2){{white-space:nowrap}}
.barcell{{width:42%}} .bar{{background:#e2e8f0;border-radius:6px;height:14px}}
.bar span{{display:block;height:14px;border-radius:6px;background:#0f766e}}
.safety{{border-left:6px solid #b42318;background:#fef3f2}}
footer{{color:#64748b;font-size:13.5px;line-height:1.6}}
</style></head><body>
<header><h1>90-Day Autonomous Inspection Pilot Dashboard</h1>
<p>Decision-grade pilot operating system: staged deployment, measurable Day 90 gates, and
expansion economics under explicit assumptions. Base-case mature phase (Days 61-90) shown in cards.</p></header>
<main>
<div class="cards">{card_html}</div>
<section class="safety"><h2>Safety status (separate, absolute)</h2>
<p class="note">Safety is never averaged into a score. Any safety-critical incident stops operation,
preserves evidence, and requires formal review before restart. The Monte Carlo gate probabilities below
cover only the six measurable operational/economic gates.</p></section>
<section><h2>Scenario economics</h2>
<p class="note">The 90-day pilot carries one-time deployment cost and is expected to net negative;
the Day 90 decision turns on the expansion run rate, safety, adoption, and support evidence.
All inputs are illustrative planning assumptions, not a customer ROI forecast.</p>
<table><tr><th>Scenario</th><th>Completed (90d)</th><th>Pilot net</th><th>Pilot $/completed</th>
<th>Expansion annual net</th><th>Run-rate $/completed</th><th>Payback after expansion</th></tr>
{scenario_rows}</table></section>
<section><h2>Day 90 gate pass probability</h2>
<p class="note">Monte Carlo, n={mc['n']:,} draws, seed {mc['seed']}. All six gates pass together in
<strong>{mc['joint_gate_pass_probability']:.1%}</strong> of draws; expansion annual net is positive in
<strong>{mc['annual_net_positive_probability']:.1%}</strong>. The binding constraints are completion
precision and run-rate cost, which is where pilot evidence and commercial negotiation should focus.</p>
<table><tr><th>Gate</th><th></th><th>Pass probability</th></tr>{gate_rows}</table></section>
<section><h2>Monte Carlo outcome ranges</h2>
<table><tr><th>Outcome</th><th>P10</th><th>Median</th><th>P90</th></tr>{mc_rows}</table></section>
<section><h2>Sensitivity: expansion annual net</h2>
<p class="note">One-at-a-time variants around the base case. Value per inspection, mature demand,
and platform cost dominate; intervention burden matters operationally but is not the largest
economic swing at base-case operator minutes.</p>
<table><tr><th>Driver</th><th>Downside</th><th>Upside</th><th>Swing</th></tr>{sens_rows}</table></section>
<section><h2>Statistical readiness</h2>
<p class="note">Scheduled tasks required for gate-rate precision (normal/Poisson planning approximations).
Stratify by zone, shift, and condition; no stratum should be judged on a handful of missions.</p>
<table><tr><th>Metric</th><th>Precision target</th><th>Tasks required</th><th>Purpose</th></tr>{stats_rows}</table></section>
<footer>Generated by <code>python3 src/run_model.py</code>. Companion projects:
<a href="https://github.com/niharsrikantappa/autonomous-site-inspection-simulator">Deployment Simulator</a> (how missions fail and scale) and
<a href="https://github.com/niharsrikantappa/autonomy-telemetry-incident-triage">Telemetry and Incident Triage Analyzer</a> (how to diagnose operations).
Illustrative planning model; no confidential customer information and no real customer deployment is claimed.</footer>
</main></body></html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quick", action="store_true",
                        help="500 Monte Carlo draws instead of 4,000")
    parser.add_argument("--draws", type=int, default=None)
    parser.add_argument("--seed", type=int, default=pm.SEED)
    args = parser.parse_args()
    draws = args.draws or (500 if args.quick else 4000)
    start = time.time()

    results = {name: pm.evaluate(factory())
               for name, factory in pm.SCENARIOS.items()}
    mc = pm.monte_carlo(n=draws, seed=args.seed)
    sens = pm.sensitivity()
    stats = pm.statistical_readiness()

    out_dir = ROOT / "results" / "model"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary = {
        "seed": args.seed,
        "monte_carlo_draws": draws,
        "assumptions": {name: asdict(factory())
                        for name, factory in pm.SCENARIOS.items()},
        "scenarios": results,
        "monte_carlo": mc,
        "sensitivity": sens,
        "statistical_readiness": stats,
        "notes": [
            "Illustrative planning assumptions, not field evidence or a customer ROI forecast.",
            "Mature-phase base inputs mirror Simulation v2 adaptive-policy planning values.",
            "Safety is an absolute stop rule and is excluded from gate probabilities.",
        ],
    }
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    write_csv(out_dir / "scenarios.csv", [_flat(r) for r in results.values()])
    write_csv(out_dir / "sensitivity.csv", sens)
    write_csv(out_dir / "statistical-readiness.csv", stats)

    media = visuals.build_all(results, mc, sens, ROOT / "media" / "v2")
    (ROOT / "dashboard.html").write_text(
        dashboard_html(results, mc, sens, stats))

    base = results["base"]
    print(f"Base: completed={base['completed_inspections']:,.0f} "
          f"pilot_net={money(base['pilot_net'])} "
          f"annual_net={money(base['annual_net'])} "
          f"run-rate $/completed=${base['run_rate_cost_per_completed']:.2f}")
    print(f"Monte Carlo n={draws:,}: joint gate pass "
          f"{mc['joint_gate_pass_probability']:.1%}, "
          f"P(annual net > 0) {mc['annual_net_positive_probability']:.1%}")
    print(f"Wrote {len(media)} visuals, dashboard.html, results/model/* "
          f"in {time.time() - start:.1f}s")


if __name__ == "__main__":
    main()
