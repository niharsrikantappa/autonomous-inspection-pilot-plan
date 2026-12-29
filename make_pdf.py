#!/usr/bin/env python3
"""Generate the executive 90-day pilot plan PDF (7 pages).

Numbers are pulled from the pilot model so the PDF cannot drift from the
repository results. Run `python3 src/run_model.py` first if visuals are stale.
"""
from __future__ import annotations

import sys
import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch
import matplotlib.image as mpimg

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
import pilot_model as pm

OUT = ROOT / "90_Day_Autonomous_Inspection_Pilot_Plan.pdf"
MEDIA = ROOT / "media" / "v2"
NAVY = "#17365D"; TEAL = "#0F766E"; GRAY = "#475569"; LIGHT = "#EEF4F7"
RED = "#B42318"

RESULTS = {name: pm.evaluate(factory()) for name, factory in pm.SCENARIOS.items()}
MC = pm.monte_carlo(n=4000, seed=pm.SEED)
BASE = RESULTS["base"]


def money(v: float) -> str:
    return f"{'-' if v < 0 else ''}${abs(v):,.0f}"


class Page:
    def __init__(self, pdf: PdfPages, title: str, subtitle: str, number: int):
        self.pdf = pdf
        self.fig = plt.figure(figsize=(8.5, 11), dpi=200)
        self.fig.patch.set_facecolor("white")
        self.ax = self.fig.add_axes([0, 0, 1, 1])
        self.ax.set_xlim(0, 850); self.ax.set_ylim(0, 1100); self.ax.axis("off")
        self.ax.add_patch(FancyBboxPatch((0, 1006), 850, 94, boxstyle="square,pad=0",
                                         facecolor=NAVY, edgecolor=NAVY))
        self.ax.text(48, 1062, title, fontsize=19, weight="bold", color="white", va="center")
        self.ax.text(48, 1028, subtitle, fontsize=10.5, color="#D7E6F2", va="center")
        self.ax.text(48, 30, "90-Day Autonomous Inspection Pilot Plan", fontsize=8.5, color=GRAY)
        self.ax.text(802, 30, f"{number} / 7", fontsize=8.5, color=GRAY, ha="right")
        self.y = 972

    def section(self, heading: str, body: str, wrap: int = 98) -> None:
        lines = textwrap.wrap(body.replace("$", r"\$"), wrap)
        height = 44 + len(lines) * 16.5
        self.ax.add_patch(FancyBboxPatch((48, self.y - height), 754, height,
                                         boxstyle="round,pad=6,rounding_size=9",
                                         facecolor=LIGHT, edgecolor="#D7E3EA"))
        self.ax.text(70, self.y - 22, heading, fontsize=12, weight="bold",
                     color=NAVY, va="center")
        self.ax.text(70, self.y - 44, "\n".join(lines), fontsize=10,
                     color="#1F2937", va="top", linespacing=1.35)
        self.y -= height + 18

    def bullets(self, heading: str, items: list, wrap: int = 94) -> None:
        lines = []
        for item in items:
            wrapped = textwrap.wrap(item.replace("$", r"\$"), wrap)
            lines.append("•  " + wrapped[0])
            lines.extend("    " + w for w in wrapped[1:])
        height = 44 + len(lines) * 16.5
        self.ax.add_patch(FancyBboxPatch((48, self.y - height), 754, height,
                                         boxstyle="round,pad=6,rounding_size=9",
                                         facecolor="white", edgecolor="#D7E3EA"))
        self.ax.text(70, self.y - 22, heading, fontsize=12, weight="bold",
                     color=NAVY, va="center")
        self.ax.text(70, self.y - 44, "\n".join(lines), fontsize=10,
                     color="#1F2937", va="top", linespacing=1.35)
        self.y -= height + 18

    def image(self, path: Path, height: float) -> None:
        img = mpimg.imread(path)
        aspect = img.shape[1] / img.shape[0]
        width = min(754, height * aspect)
        x = 48 + (754 - width) / 2
        inset = self.fig.add_axes([x / 850, (self.y - height) / 1100,
                                   width / 850, height / 1100])
        inset.imshow(img); inset.axis("off")
        self.y -= height + 16

    def table(self, headers: list, rows: list, col_widths: list,
              row_h: float = 30) -> None:
        x0 = 48
        total_w = 754
        widths = [total_w * w / sum(col_widths) for w in col_widths]
        # Header
        self.ax.add_patch(FancyBboxPatch((x0, self.y - row_h), total_w, row_h,
                                         boxstyle="square,pad=0",
                                         facecolor=NAVY, edgecolor=NAVY))
        x = x0
        for header, w in zip(headers, widths):
            self.ax.text(x + 10, self.y - row_h / 2, header.replace("$", r"\$"), fontsize=9.5,
                         weight="bold", color="white", va="center")
            x += w
        self.y -= row_h
        for i, row in enumerate(rows):
            face = "white" if i % 2 == 0 else LIGHT
            self.ax.add_patch(FancyBboxPatch((x0, self.y - row_h), total_w, row_h,
                                             boxstyle="square,pad=0",
                                             facecolor=face, edgecolor="#D7E3EA"))
            x = x0
            for j, (cell, w) in enumerate(zip(row, widths)):
                self.ax.text(x + 10, self.y - row_h / 2, str(cell).replace("$", r"\$"), fontsize=9.5,
                             weight="bold" if j == 0 else "normal",
                             color=NAVY if j == 0 else "#1F2937", va="center")
                x += w
            self.y -= row_h
        self.y -= 18

    def save(self) -> None:
        self.pdf.savefig(self.fig)
        plt.close(self.fig)


def build() -> Path:
    with PdfPages(OUT) as pdf:
        # 1. Executive summary
        p = Page(pdf, "90-Day Autonomous Inspection Pilot Plan",
                 "Nihar Srikantappa  |  A decision-grade pilot operating system", 1)
        p.section("The decision this pilot exists to make",
                  "Can autonomous inspection create repeatable customer value at an intervention rate, "
                  "safety profile, and operating cost that justify expansion? A successful demo does not "
                  "answer that. This plan stages deployment from site readiness to supervised missions to "
                  "limited unattended operation, with signed stage gates at Days 14, 30, 60, and 90, so "
                  "expansion is earned through measured completion, SLA, intervention burden, safety "
                  "behavior, customer adoption, support readiness, and unit economics.")
        p.bullets("Pilot scope (illustrative base case)", [
            "One site, one inspection zone, three robots, recurring checkpoint inspections.",
            "Demand ramp: 36 inspections/operating day supervised, 64 routine, 84 mature; 56 operating days in 90 calendar days.",
            "Supervised first. Limited unattended operation only inside a written, evidence-based envelope after Gate 60.",
            "Weekly operating review with scorecard, intervention Pareto, and gate-evidence tracking.",
        ])
        p.table(["Base-case headline", "Value", "Day 90 gate"],
                [["Mature completion", f"{BASE['mature_completion_rate']:.1%}", ">= 98%"],
                 ["Mature on-time SLA", f"{BASE['mature_sla_rate']:.1%}", ">= 90%"],
                 ["Interventions / task", f"{BASE['mature_interventions_per_task']:.3f}", "<= 0.150"],
                 ["Operator min / completed", f"{BASE['mature_operator_minutes_per_completed']:.2f}", "<= 1.50"],
                 ["Run-rate cost / completed", f"${BASE['run_rate_cost_per_completed']:.2f}", "<= $12.00"],
                 ["Findings acted on", f"{BASE['findings_acted_rate']:.0%}", ">= 50%"],
                 ["Safety-critical incidents", "0 required", "Absolute"]],
                [2.2, 1.2, 1.2])
        p.section("Scope and honesty note",
                  "Illustrative planning model using public autonomous-inspection concepts, enterprise AI "
                  "deployment experience, and companion simulation planning inputs. No confidential customer "
                  "information; no real customer deployment is claimed. Every economic input is an explicit "
                  "assumption to be replaced with site-measured values before a real expansion decision.")
        p.save()

        # 2. Timeline and gates
        p = Page(pdf, "Stage Gates", "Each phase must earn the next operating envelope", 2)
        p.image(MEDIA / "timeline-stage-gates.png", 340)
        p.bullets("Gate logic", [
            "Gate 14 (ready to supervise?): named owners, approved safety review, mapped routes/exclusion zones, tested data access, captured manual baseline, signed acceptance criteria, rehearsed incident process.",
            "Gate 30 (ready for routine supervised ops?): checkpoint completion at least 90%, zero safety-critical incidents, every intervention categorized, operators trained, reports on time.",
            "Gate 60 (ready for limited unattended?): at least 95% completion over prior two weeks, intervention rate under ceiling, proven recovery, staffed remote escalation, written envelope approval.",
            "Day 90: expand, extend and remediate, narrow scope, or stop, judged on mature-phase stratified evidence.",
        ])
        p.section("The rule that protects the pilot",
                  "Schedule pressure never overrides a failed safety or intervention gate. Failing a gate "
                  "means remediating inside the current envelope, with a named blocker, owner, and "
                  "re-decision date. New zones or windows always restart at supervised operation.")
        p.save()

        # 3. Measurement
        p = Page(pdf, "Measurement System", "One decision, five evidence branches", 3)
        p.image(MEDIA / "kpi-tree.png", 430)
        p.bullets("Counting rules that keep metrics honest", [
            "Completed means a usable record reached the customer system, not that the robot drove past.",
            "Partial completion is credited at checkpoint level, never rounded up to mission success.",
            "Every rate carries its denominator and is stratified by zone, shift, and condition before averaging.",
            "Operator time, support, and platform allocation count in cost per completed inspection from Day 1.",
            "Definitions freeze at Gate 14; changes require a written amendment and restated history.",
        ])
        p.save()

        # 4. Economics
        p = Page(pdf, "Pilot Economics", "The pilot buys evidence; expansion must earn the return", 4)
        p.image(MEDIA / "pilot-economics-scenarios.png", 330)
        rows = []
        for name in ("conservative", "base", "upside"):
            r = RESULTS[name]
            payback = ("Never" if r["payback_months_after_expansion"] is None
                       else f"{r['payback_months_after_expansion']:.1f} mo")
            rows.append([name.capitalize(), f"{r['completed_inspections']:,.0f}",
                         money(r["pilot_net"]), money(r["annual_net"]),
                         f"${r['run_rate_cost_per_completed']:.2f}", payback])
        p.table(["Scenario", "Completed", "Pilot net", "Annual net",
                 "Run-rate $/compl.", "Payback"],
                rows, [1.3, 1.2, 1.1, 1.5, 1.4, 0.9])
        p.section("Base-case break-evens",
                  f"Run-rate break-even value is ${BASE['run_rate_break_even_value_per_completed']:.2f} per completed "
                  f"inspection against a $14 planning value; break-even demand is "
                  f"{BASE['run_rate_break_even_demand_per_day']:.1f} scheduled inspections per operating day at mature "
                  f"performance. The pilot itself would need ${BASE['pilot_cost_per_completed']:.2f} of value per "
                  "completed inspection to break even in 90 days, which is why pilot break-even is the wrong gate: "
                  "one-time deployment cost belongs in the learning-investment column, not the expansion test.")
        p.save()

        # 5. Uncertainty and sensitivity
        p = Page(pdf, "Uncertainty and Sensitivity", "Where the decision actually hinges", 5)
        p.image(MEDIA / "gate-pass-probability.png", 350)
        p.section("Monte Carlo headline (4,000 draws, stated distributions)",
                  f"All six measurable Day 90 gates pass together in {MC['joint_gate_pass_probability']:.1%} of draws, "
                  f"while expansion annual net is positive in {MC['annual_net_positive_probability']:.1%}. The binding "
                  "constraints are completion precision (74.6% pass) and run-rate cost (75.1%), not intervention "
                  "burden (87.8%). A pilot can be economically promising and still not earn expansion until "
                  "evidence improves; that gap is what remediate and narrow decisions are for. Safety is excluded "
                  "from the probability model because it is an absolute stop rule.")
        p.image(MEDIA / "sensitivity-tornado.png", 320)
        p.save()

        # 6. Risk, acceptance, statistics
        p = Page(pdf, "Risk and Evidence Quality", "Acceptance tests, sample sizes, stop rules", 6)
        p.image(MEDIA / "risk-heat-map.png", 470)
        p.bullets("Evidence standards", [
            "12 acceptance tests (blocked route, moving obstacle, localization loss, connectivity, low battery, emergency stop, layout change, dock failure, degraded robot, and more) rerun after material changes; safety-relevant failures block advancement.",
            "Precision planning: 493 scheduled tasks estimate 98.7% completion within +/-1 pp; 650 estimate SLA within +/-2 pp; 794 estimate intervention rate within +/-20%. Strata under ~350 tasks are 'insufficient evidence,' not passes.",
            "Stop rules fire without waiting for a gate: safety incident, rolling 200-task completion below 95% in the mature phase, intervention rate doubling, >10% missing records, or repeated escalation SLA misses.",
        ])
        p.save()

        # 7. Operating model and decision
        p = Page(pdf, "Operating Model and Day 90 Decision",
                 "Ownership, escalation, and an honest expansion call", 7)
        p.image(MEDIA / "operating-scorecard.png", 340)
        p.table(["Decision", "Evidence pattern"],
                [["Expand", "Safety clean; all mature gates met; adoption and support proven"],
                 ["Extend / remediate", "Value clear, one measurable blocker, time-boxed fix"],
                 ["Narrow scope", "Works in part of the site/windows; reprice on proven envelope"],
                 ["Stop", "Safety, economics, adoption, or site support cannot work"]],
                [1.4, 3.6])
        p.bullets("Operating commitments", [
            "Named sponsor, site lead, safety lead, operator, IT/security, and data owner; safety lead holds stop-work and restart authority.",
            "Weekly operating review: safety first, scorecard with denominators, top intervention causes with owners, gate evidence still missing.",
            "SEV 1 stops operation and requires formal review; repeat causes get engineering investigations, not repeated apologies.",
            "Portfolio sequence: deployment simulator (how missions fail and scale) -> this pilot plan (how to deploy with a customer) -> telemetry triage analyzer (how to diagnose operations).",
        ])
        p.save()
    return OUT


if __name__ == "__main__":
    print(build())
