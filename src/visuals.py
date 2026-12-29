#!/usr/bin/env python3
"""Visual assets for the 90-day pilot operating system (media/v2/)."""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

NAVY = "#17365D"
TEAL = "#0F766E"
TEAL_LIGHT = "#CCEBE6"
AMBER = "#D97706"
AMBER_LIGHT = "#FEF3C7"
RED = "#B42318"
RED_LIGHT = "#FEE4E2"
GRAY = "#475569"
LIGHT = "#EEF4F7"
GREEN = "#027A48"
GREEN_LIGHT = "#D3F8DF"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#CBD5E1",
    "axes.labelcolor": NAVY,
    "xtick.color": GRAY,
    "ytick.color": GRAY,
    "text.color": "#1F2937",
})


def _save(fig, path: Path) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return path


def _box(ax, x, y, w, h, face, edge="#CBD5E1", radius=0.02):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                                boxstyle=f"round,pad=0.004,rounding_size={radius}",
                                facecolor=face, edgecolor=edge, linewidth=1.1))


def timeline(out: Path) -> Path:
    fig, ax = plt.subplots(figsize=(13.5, 4.6))
    ax.set_xlim(0, 100); ax.set_ylim(0, 34); ax.axis("off")
    ax.text(50, 32.2, "90-day pilot: each phase must earn the next operating envelope",
            ha="center", fontsize=15, weight="bold", color=NAVY)
    phases = [
        (1, 14, "DISCOVERY &\nREADINESS", "Site survey, safety\ncase, baseline,\nacceptance criteria", LIGHT, NAVY),
        (15, 30, "SUPERVISED\nDEPLOYMENT", "Acceptance tests,\noperator present,\nintervention logging", TEAL_LIGHT, TEAL),
        (31, 60, "ROUTINE OPERATIONS\n& OPTIMIZATION", "Normal site variation,\nrepeatability, unit economics", "#DBEAFE", NAVY),
        (61, 90, "LIMITED UNATTENDED\n+ EXPANSION DECISION", "Approved envelope only,\non-call operator, Day 90 call", GREEN_LIGHT, GREEN),
    ]
    x0, x1 = 3, 97
    def X(day): return x0 + (day - 1) / 89 * (x1 - x0)
    for start, end, title, body, face, accent in phases:
        x, w = X(start), X(end + 1) - X(start) - 0.7
        _box(ax, x, 12.5, w, 15.5, face, edge=accent)
        ax.text(x + w / 2, 25.6, title, ha="center", va="center",
                fontsize=10.5, weight="bold", color=accent)
        ax.text(x + w / 2, 20.2, body, ha="center", va="center", fontsize=8.6, color=GRAY, linespacing=1.45)
        ax.text(x + w / 2, 14.6, f"Days {start}-{end}", ha="center",
                fontsize=9, weight="bold", color=NAVY)
    gates = [(14, "GATE 14\nReady to\nsupervise?"), (30, "GATE 30\nReady for\nroutine ops?"),
             (60, "GATE 60\nReady for limited\nunattended?"), (90, "DAY 90\nExpand / remediate\n/ narrow / stop")]
    for day, label in gates:
        gx = X(day + 0.5)
        ax.plot([gx], [10.6], marker="D", markersize=13, color=AMBER,
                markeredgecolor="white", markeredgewidth=1.4, zorder=5)
        ax.text(gx, 6.4, label, ha="center", va="top", fontsize=8.6,
                weight="bold", color=NAVY)
    ax.annotate("", xy=(97.5, 10.6), xytext=(2.5, 10.6),
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=2))
    ax.text(50, 0.4, "Schedule pressure never overrides a failed safety or intervention gate. "
            "Failing a gate means remediate inside the current envelope.",
            ha="center", fontsize=9, style="italic", color=GRAY)
    return _save(fig, out)


def kpi_tree(out: Path) -> Path:
    fig, ax = plt.subplots(figsize=(13.5, 6.4))
    ax.set_xlim(0, 100); ax.set_ylim(0, 48); ax.axis("off")
    ax.text(50, 46.4, "KPI tree: one decision, five evidence branches",
            ha="center", fontsize=15, weight="bold", color=NAVY)
    _box(ax, 27, 39.5, 46, 5.2, NAVY, edge=NAVY)
    ax.text(50, 42.1, "DAY 90: EXPAND / REMEDIATE / NARROW / STOP",
            ha="center", va="center", fontsize=10.5, weight="bold", color="white")
    branches = [
        ("SAFETY\n(non-negotiable)", ["Safety-critical incidents = 0", "Near misses explained",
                                      "Stop-work authority exercised"], RED_LIGHT, RED),
        ("MISSION\nOUTCOME", ["Completion >= 98% (mature)", "On-time SLA >= 90%",
                               "Checkpoint completion"], TEAL_LIGHT, TEAL),
        ("AUTONOMY\nQUALITY", ["Interventions/task <= 0.15", "Auto-recovery rate",
                                "Repeat-cause share"], "#DBEAFE", NAVY),
        ("CUSTOMER\nVALUE", ["Findings acted on >= 50%", "Delivery latency",
                              "Active users / workflow fit"], AMBER_LIGHT, AMBER),
        ("ECONOMICS\n& SUPPORT", ["Run-rate cost/completed\n<= $12", "Operator min/completed\n<= 1.5",
                                   "Availability, MTTR"], GREEN_LIGHT, GREEN),
    ]
    for i, (title, items, face, accent) in enumerate(branches):
        x = 2 + i * 19.6
        cx = x + 9
        ax.add_patch(FancyArrowPatch((50, 39.5), (cx, 33.6),
                                     arrowstyle="-", color="#94A3B8", lw=1.4,
                                     connectionstyle="arc3,rad=0"))
        _box(ax, x, 27.5, 18, 6.1, face, edge=accent)
        ax.text(cx, 30.55, title, ha="center", va="center", fontsize=10,
                weight="bold", color=accent)
        _box(ax, x, 8.5, 18, 17.5, "white")
        ax.text(cx, 23.8, "\n\n".join(items), ha="center", va="top", fontsize=8.7, color="#1F2937")
    ax.text(50, 4.6, "Safety is an absolute gate, not a trade-off. The other branches use mature-phase "
            "(Days 61-90) evidence with pre-agreed thresholds.",
            ha="center", fontsize=9.5, style="italic", color=GRAY)
    ax.text(50, 1.6, "Thresholds shown are the illustrative base-case gates in the pilot model; "
            "final thresholds are signed off with the customer at Gate 14.",
            ha="center", fontsize=9, color=GRAY)
    return _save(fig, out)


def risk_heat_map(out: Path) -> Path:
    # (risk, likelihood 1-5, impact 1-5, owner)
    risks = [
        ("Safety incident /\nunexplained near miss", 1.6, 5.0, "Safety lead"),
        ("Unattended operation\nbefore evidence", 2.6, 4.6, "TPM"),
        ("Localization degradation", 3.4, 4.0, "Engineering"),
        ("Site changes faster\nthan mission updates", 4.4, 3.6, "TPM / site lead"),
        ("Data not used in\ncustomer workflow", 3.2, 4.4, "Sponsor"),
        ("Intervention labor\ncost hidden", 3.6, 3.2, "TPM"),
        ("Connectivity dead zones", 3.8, 2.8, "IT / security"),
        ("Change regression", 2.8, 3.4, "Engineering"),
        ("Champion leaves /\npriorities shift", 2.4, 3.8, "Sponsor"),
        ("Support heroics\n(not scalable)", 3.0, 2.6, "Field ops"),
    ]
    fig, ax = plt.subplots(figsize=(10.5, 7.2))
    for li in range(1, 6):
        for im in range(1, 6):
            score = li * im
            color = GREEN_LIGHT if score <= 6 else AMBER_LIGHT if score <= 12 else RED_LIGHT
            ax.add_patch(plt.Rectangle((li - 0.5, im - 0.5), 1, 1,
                                       facecolor=color, edgecolor="white", lw=2))
    for label, li, im, owner in risks:
        ax.scatter([li], [im], s=190, color=NAVY, edgecolors="white", linewidths=1.4, zorder=5)
        ax.annotate(f"{label}\n({owner})", (li, im), fontsize=7.8, color=NAVY,
                    xytext=(7, 7), textcoords="offset points", weight="bold")
    ax.set_xlim(0.5, 5.9); ax.set_ylim(0.5, 5.7)
    ax.set_xticks(range(1, 6)); ax.set_yticks(range(1, 6))
    ax.set_xticklabels(["Rare", "Unlikely", "Possible", "Likely", "Almost certain"])
    ax.set_yticklabels(["Minimal", "Minor", "Moderate", "Major", "Severe"])
    ax.set_xlabel("Likelihood during 90-day pilot", fontsize=11)
    ax.set_ylabel("Impact on safety, trust, or expansion case", fontsize=11)
    ax.set_title("Pilot risk heat map (pre-mitigation planning view)",
                 fontsize=14, weight="bold", color=NAVY, pad=14)
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    fig.text(0.5, 0.01, "Positions are planning judgments to prioritize mitigations and gate evidence, "
             "not measured probabilities. See docs/risk-register.md.",
             ha="center", fontsize=9, style="italic", color=GRAY)
    return _save(fig, out)


def scenario_chart(results: dict, out: Path) -> Path:
    names = ["conservative", "base", "upside"]
    labels = ["Conservative", "Base", "Upside"]
    pilot_net = [results[n]["pilot_net"] / 1000 for n in names]
    annual_net = [results[n]["annual_net"] / 1000 for n in names]
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2),
                             gridspec_kw={"width_ratios": [1.35, 1]})
    x = range(3); w = 0.36
    ax = axes[0]
    b1 = ax.bar([i - w / 2 for i in x], pilot_net, w, color="#94A3B8", label="90-day pilot net")
    b2 = ax.bar([i + w / 2 for i in x], annual_net, w, color=TEAL, label="Expansion annual net (run rate)")
    ax.axhline(0, color=NAVY, lw=1.2)
    ax.set_xticks(list(x)); ax.set_xticklabels(labels)
    ax.set_ylabel("$ thousands")
    ax.set_title("Pilot is a paid learning investment;\nexpansion must earn the return",
                 fontsize=12.5, weight="bold", color=NAVY)
    ax.legend(frameon=False, fontsize=9.5)
    ax.grid(axis="y", color="#E2E8F0", lw=0.8); ax.set_axisbelow(True)
    for bars in (b1, b2):
        for bar in bars:
            v = bar.get_height()
            ax.text(bar.get_x() + bar.get_width() / 2, v + (6 if v >= 0 else -6),
                    f"${v:,.0f}k", ha="center", va="bottom" if v >= 0 else "top",
                    fontsize=9.5, weight="bold", color=NAVY)
    ax2 = axes[1]
    pilot_cpc = [results[n]["pilot_cost_per_completed"] for n in names]
    run_cpc = [results[n]["run_rate_cost_per_completed"] for n in names]
    ax2.bar([i - w / 2 for i in x], pilot_cpc, w, color="#94A3B8", label="Pilot cost / completed")
    ax2.bar([i + w / 2 for i in x], run_cpc, w, color=NAVY, label="Run-rate cost / completed")
    ax2.axhline(14, color=AMBER, lw=2, ls="--", label="Base value / completed ($14)")
    ax2.set_xticks(list(x)); ax2.set_xticklabels(labels)
    ax2.set_ylabel("$ per completed inspection")
    ax2.set_title("Cost per completed inspection\nvs. value per completed inspection",
                  fontsize=12.5, weight="bold", color=NAVY)
    ax2.legend(frameon=False, fontsize=9.5)
    ax2.grid(axis="y", color="#E2E8F0", lw=0.8); ax2.set_axisbelow(True)
    fig.suptitle("Pilot economics scenarios (illustrative assumptions, not a customer ROI forecast)",
                 fontsize=13.5, weight="bold", color=NAVY)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    return _save(fig, out)


def tornado_chart(rows: list, out: Path) -> Path:
    rows = list(reversed(rows))
    fig, ax = plt.subplots(figsize=(12.5, 6.2))
    base = rows[0]["base_annual_net"] / 1000
    y = range(len(rows))
    lows = [r["downside_annual_net"] / 1000 for r in rows]
    highs = [r["upside_annual_net"] / 1000 for r in rows]
    ax.barh(y, [base - lo for lo in lows], left=lows, color="#F59E0B", height=0.58,
            label="Downside variant")
    ax.barh(y, [hi - base for hi in highs], left=[base] * len(rows), color=TEAL,
            height=0.58, label="Upside variant")
    ax.axvline(0, color=RED, lw=1.6, ls="--")
    ax.axvline(base, color=NAVY, lw=1.6)
    ax.set_yticks(list(y)); ax.set_yticklabels([r["driver"] for r in rows], fontsize=10)
    ax.set_xlabel("Expansion annual net, $ thousands (base case marked)")
    ax.set_title("What actually moves the expansion case? One-at-a-time sensitivity",
                 fontsize=13.5, weight="bold", color=NAVY)
    ax.grid(axis="x", color="#E2E8F0", lw=0.8); ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=10, loc="lower right")
    for i, r in enumerate(rows):
        ax.text(r["downside_annual_net"] / 1000 - 3, i, f"${r['downside_annual_net']/1000:,.0f}k",
                ha="right", va="center", fontsize=9, color=GRAY)
        ax.text(r["upside_annual_net"] / 1000 + 3, i, f"${r['upside_annual_net']/1000:,.0f}k",
                ha="left", va="center", fontsize=9, color=GRAY)
    fig.text(0.5, 0.01, "Variants: value/demand/platform +/-20%, interventions -30%/+30%, "
             "operator minutes and support +/-25%, completion and availability to stated bounds.",
             ha="center", fontsize=9, style="italic", color=GRAY)
    return _save(fig, out)


def gate_probability_chart(mc: dict, out: Path) -> Path:
    labels = {
        "mature_completion_rate": "Completion >= 98%",
        "mature_sla_rate": "SLA >= 90%",
        "mature_interventions_per_task": "Interventions/task <= 0.15",
        "mature_operator_minutes_per_completed": "Operator min/completed <= 1.5",
        "run_rate_cost_per_completed": "Run-rate cost/completed <= $12",
        "findings_acted_rate": "Findings acted on >= 50%",
    }
    items = [(labels[k], v * 100) for k, v in mc["gate_pass_probability"].items()]
    items.sort(key=lambda t: t[1])
    fig, ax = plt.subplots(figsize=(11.5, 5.6))
    colors = [TEAL if v >= 75 else AMBER if v >= 55 else RED for _, v in items]
    bars = ax.barh([i[0] for i in items], [i[1] for i in items], color=colors, height=0.58)
    joint = mc["joint_gate_pass_probability"] * 100
    ax.axvline(joint, color=NAVY, lw=2.2, ls="--",
               label=f"All six gates together: {joint:.1f}%")
    ax.set_xlim(0, 100); ax.set_xlabel("Monte Carlo pass probability (%)")
    ax.set_title(f"Day 90 gate pass probability (n={mc['n']:,} draws, stated distributions)",
                 fontsize=13, weight="bold", color=NAVY)
    ax.grid(axis="x", color="#E2E8F0", lw=0.8); ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=10.5, loc="lower right")
    for bar, (_, v) in zip(bars, items):
        ax.text(v + 1.2, bar.get_y() + bar.get_height() / 2, f"{v:.1f}%",
                va="center", fontsize=10.5, weight="bold", color=NAVY)
    fig.text(0.5, 0.01, "Safety is excluded from the probability model: any safety-critical incident "
             "stops operation regardless of the other gates.",
             ha="center", fontsize=9.5, style="italic", color=GRAY)
    return _save(fig, out)


def dashboard_visual(base: dict, mc: dict, out: Path) -> Path:
    """Sample weekly operating scorecard visual (base-case mature phase)."""
    fig, ax = plt.subplots(figsize=(13.5, 7.4))
    ax.set_xlim(0, 100); ax.set_ylim(0, 56); ax.axis("off")
    ax.add_patch(FancyBboxPatch((0, 50), 100, 6, boxstyle="square,pad=0",
                                facecolor=NAVY, edgecolor=NAVY))
    ax.text(3, 53, "PILOT OPERATING SCORECARD  |  Sample: base-case mature phase (Days 61-90)",
            fontsize=13.5, weight="bold", color="white", va="center")
    cards = [
        ("COMPLETION", f"{base['mature_completion_rate']:.1%}", "Gate >= 98%", GREEN),
        ("ON-TIME SLA", f"{base['mature_sla_rate']:.1%}", "Gate >= 90%", GREEN),
        ("INTERVENTIONS / TASK", f"{base['mature_interventions_per_task']:.3f}", "Gate <= 0.150", GREEN),
        ("OPERATOR MIN / COMPLETED", f"{base['mature_operator_minutes_per_completed']:.2f}", "Gate <= 1.50", GREEN),
        ("RUN-RATE COST / COMPLETED", f"${base['run_rate_cost_per_completed']:.2f}", "Gate <= $12.00", GREEN),
        ("FINDINGS ACTED ON", f"{base['findings_acted_rate']:.0%}", "Gate >= 50%", GREEN),
    ]
    for i, (label, value, gate, accent) in enumerate(cards):
        x = 2.5 + (i % 3) * 32.5
        y = 36.5 if i < 3 else 24.5
        _box(ax, x, y, 30, 10.5, "white", edge="#CBD5E1")
        ax.add_patch(FancyBboxPatch((x, y + 8.2), 30, 2.3, boxstyle="square,pad=0",
                                    facecolor=accent, edgecolor=accent))
        ax.text(x + 15, y + 9.35, label, ha="center", va="center",
                fontsize=9.5, weight="bold", color="white")
        ax.text(x + 15, y + 4.9, value, ha="center", va="center",
                fontsize=21, weight="bold", color=NAVY)
        ax.text(x + 15, y + 1.7, gate, ha="center", va="center", fontsize=9.5, color=GRAY)
    _box(ax, 2.5, 8.6, 95, 13.4, LIGHT)
    joint = mc["joint_gate_pass_probability"] * 100
    p_pos = mc["annual_net_positive_probability"] * 100
    ax.text(5, 19.8, "What the scorecard must also show every week", fontsize=11.5,
            weight="bold", color=NAVY)
    ax.text(5, 16.6,
            "Safety incidents and near misses  •  Top intervention causes with owners  •  Repeat-cause share  •  "
            "Availability and mean time to restore\n"
            "Delivery latency  •  Active customer users  •  Changes since last week (site, routes, software, staffing)  •  "
            "Gate evidence still missing",
            fontsize=10, color="#1F2937", va="top", linespacing=1.7)
    ax.text(5, 12.1,
            f"Planning context: under the model's stated distributions, all six measurable Day 90 gates pass together\n"
            f"in {joint:.1f}% of draws; expansion annual net is positive in {p_pos:.1f}%.",
            fontsize=9.5, style="italic", color=GRAY, va="top", linespacing=1.5)
    ax.text(50, 5.2, "Sample visual generated from model assumptions. In a live pilot every card is fed by telemetry, "
            "intervention logs, and customer workflow data.",
            ha="center", fontsize=9.5, style="italic", color=GRAY)
    ax.text(50, 2.2, "Safety status is reported separately and can stop the pilot at any time; it is never averaged into a score.",
            ha="center", fontsize=9.5, weight="bold", color=RED)
    return _save(fig, out)


def build_all(results: dict, mc: dict, sensitivity_rows: list, media_dir: Path) -> list:
    media_dir.mkdir(parents=True, exist_ok=True)
    return [
        timeline(media_dir / "timeline-stage-gates.png"),
        kpi_tree(media_dir / "kpi-tree.png"),
        risk_heat_map(media_dir / "risk-heat-map.png"),
        scenario_chart(results, media_dir / "pilot-economics-scenarios.png"),
        tornado_chart(sensitivity_rows, media_dir / "sensitivity-tornado.png"),
        gate_probability_chart(mc, media_dir / "gate-pass-probability.png"),
        dashboard_visual(results["base"], mc, media_dir / "operating-scorecard.png"),
    ]
