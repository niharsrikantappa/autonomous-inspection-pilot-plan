#!/usr/bin/env python3
"""Quantitative 90-day autonomous-inspection pilot model.

The model answers a planning question: under explicit demand, performance,
labor, and platform-cost assumptions, what does a staged 90-day pilot cost,
what operator burden does it create, and what run-rate economics would justify
expansion?

Every input is an illustrative planning assumption. Simulation v2 results
from the companion simulator repository inform the base-case mature-phase
completion, SLA, intervention, and operator-minute inputs, but they are not
field evidence and are not treated as a forecast for any specific site.

Definitions
-----------
* One "inspection" is one scheduled checkpoint inspection task that produces
  a customer-usable record (capture, timestamp, location, and report entry).
* Pilot economics include one-time deployment cost, so the 90-day pilot is
  expected to look like a paid learning investment.
* Expansion run-rate economics exclude one-time pilot deployment cost and
  annualize the mature operating envelope. The Day 90 decision should be
  based on the run rate plus safety, adoption, and support evidence, not on
  whether the pilot itself broke even.
"""
from __future__ import annotations

import math
import random
import statistics
from dataclasses import dataclass, field, replace

SEED = 20261229

# Phase calendar: (name, calendar days, operating days). Days 1-14 are
# readiness only; no customer inspections are scheduled.
PHASES = [
    ("readiness", "Days 1-14", 0),
    ("supervised", "Days 15-30", 12),
    ("routine", "Days 31-60", 22),
    ("limited_unattended", "Days 61-90", 22),
]
OPERATING_PHASES = [p[0] for p in PHASES if p[2] > 0]


@dataclass(frozen=True)
class Scenario:
    """One deterministic pilot scenario. All money values are USD."""

    name: str
    robots: int = 3
    # Scheduled inspection tasks per operating day, by operating phase.
    demand_per_day: dict = field(default_factory=lambda: {
        "supervised": 36.0, "routine": 64.0, "limited_unattended": 84.0})
    # Fraction of scheduled inspections completed, by phase. The mature
    # base value mirrors the Simulation v2 adaptive-policy completion rate.
    completion_rate: dict = field(default_factory=lambda: {
        "supervised": 0.920, "routine": 0.960, "limited_unattended": 0.987})
    # Fraction of scheduled inspections completed inside the SLA window.
    sla_rate: dict = field(default_factory=lambda: {
        "supervised": 0.760, "routine": 0.870, "limited_unattended": 0.927})
    # Operator interventions per scheduled inspection, by phase.
    interventions_per_task: dict = field(default_factory=lambda: {
        "supervised": 0.190, "routine": 0.145, "limited_unattended": 0.121})
    # Mean operator minutes consumed by one intervention, including triage,
    # guidance/recovery, and logging. 0.121 x 9.6 = 1.16 operator minutes
    # per completed inspection, matching the Simulation v2 planning input.
    operator_minutes_per_intervention: float = 9.6
    # Robot availability during scheduled windows (downtime complement).
    availability: float = 0.96
    # Value of one completed inspection: avoided manual labor plus the
    # timeliness/audit value of a same-shift digital record.
    value_per_completed: float = 14.0
    manual_minutes_per_inspection: float = 12.0
    loaded_labor_rate_per_hour: float = 50.0
    # Costs.
    one_time_deployment_cost: float = 38000.0
    platform_cost_per_robot_month: float = 4200.0
    pilot_months: float = 3.0
    supervision_cost_pilot: float = 18000.0   # supervised-phase coverage
    support_cost_pilot: float = 12000.0       # field ops, spares, reviews
    support_cost_annual: float = 42000.0      # expansion run-rate support
    # Expansion run rate.
    expansion_operating_days_per_year: int = 250
    # Adoption: share of delivered findings the customer acts on.
    findings_acted_rate: float = 0.58

    def validate(self) -> None:
        for phase in OPERATING_PHASES:
            for label, table in (("demand", self.demand_per_day),
                                 ("completion", self.completion_rate),
                                 ("sla", self.sla_rate),
                                 ("interventions", self.interventions_per_task)):
                if phase not in table:
                    raise ValueError(f"{self.name}: missing {label} for {phase}")
            if not 0.0 <= self.completion_rate[phase] <= 1.0:
                raise ValueError(f"{self.name}: completion out of bounds")
            if not 0.0 <= self.sla_rate[phase] <= self.completion_rate[phase]:
                raise ValueError(f"{self.name}: SLA cannot exceed completion")
            if self.demand_per_day[phase] < 0 or self.interventions_per_task[phase] < 0:
                raise ValueError(f"{self.name}: negative demand/interventions")
        if self.robots < 1:
            raise ValueError("robots must be >= 1")
        if not 0.0 < self.availability <= 1.0:
            raise ValueError("availability out of bounds")


def base_scenario() -> Scenario:
    return Scenario(name="base")


def conservative_scenario() -> Scenario:
    return Scenario(
        name="conservative",
        demand_per_day={"supervised": 28.0, "routine": 48.0,
                        "limited_unattended": 62.0},
        completion_rate={"supervised": 0.880, "routine": 0.925,
                         "limited_unattended": 0.955},
        sla_rate={"supervised": 0.680, "routine": 0.780,
                  "limited_unattended": 0.845},
        interventions_per_task={"supervised": 0.260, "routine": 0.205,
                                "limited_unattended": 0.175},
        operator_minutes_per_intervention=12.5,
        availability=0.92,
        value_per_completed=11.0,
        one_time_deployment_cost=46000.0,
        platform_cost_per_robot_month=4800.0,
        supervision_cost_pilot=22000.0,
        support_cost_pilot=15000.0,
        support_cost_annual=52000.0,
        findings_acted_rate=0.42,
    )


def upside_scenario() -> Scenario:
    return Scenario(
        name="upside",
        demand_per_day={"supervised": 44.0, "routine": 78.0,
                        "limited_unattended": 100.0},
        completion_rate={"supervised": 0.950, "routine": 0.978,
                         "limited_unattended": 0.993},
        sla_rate={"supervised": 0.830, "routine": 0.920,
                  "limited_unattended": 0.962},
        interventions_per_task={"supervised": 0.150, "routine": 0.112,
                                "limited_unattended": 0.092},
        operator_minutes_per_intervention=8.0,
        availability=0.98,
        value_per_completed=17.0,
        one_time_deployment_cost=33000.0,
        platform_cost_per_robot_month=3800.0,
        supervision_cost_pilot=15000.0,
        support_cost_pilot=10000.0,
        support_cost_annual=38000.0,
        findings_acted_rate=0.70,
    )


SCENARIOS = {"conservative": conservative_scenario,
             "base": base_scenario,
             "upside": upside_scenario}


def evaluate(scn: Scenario) -> dict:
    """Deterministic pilot + expansion run-rate evaluation."""
    scn.validate()
    op_days = {name: days for name, _, days in PHASES}
    scheduled = {p: scn.demand_per_day[p] * op_days[p] * scn.availability
                 for p in OPERATING_PHASES}
    completed = {p: scheduled[p] * scn.completion_rate[p] for p in OPERATING_PHASES}
    on_time = {p: scheduled[p] * scn.sla_rate[p] for p in OPERATING_PHASES}
    interventions = {p: scheduled[p] * scn.interventions_per_task[p]
                     for p in OPERATING_PHASES}
    total_scheduled = sum(scheduled.values())
    total_completed = sum(completed.values())
    total_on_time = sum(on_time.values())
    total_interventions = sum(interventions.values())
    operator_minutes = total_interventions * scn.operator_minutes_per_intervention
    operator_hours = operator_minutes / 60.0
    # FTE burden spread over the 56 operating days at 8 h/day.
    operator_fte = operator_hours / (sum(op_days[p] for p in OPERATING_PHASES) * 8.0)
    operator_cost = operator_hours * scn.loaded_labor_rate_per_hour
    platform_cost = (scn.robots * scn.platform_cost_per_robot_month
                     * scn.pilot_months)
    pilot_cost = (scn.one_time_deployment_cost + platform_cost
                  + scn.supervision_cost_pilot + scn.support_cost_pilot
                  + operator_cost)
    pilot_value = total_completed * scn.value_per_completed
    manual_hours_avoided = (total_completed
                            * scn.manual_minutes_per_inspection / 60.0)

    # Expansion run rate: mature phase performance, full year.
    mature = "limited_unattended"
    annual_scheduled = (scn.demand_per_day[mature]
                        * scn.expansion_operating_days_per_year
                        * scn.availability)
    annual_completed = annual_scheduled * scn.completion_rate[mature]
    annual_interventions = annual_scheduled * scn.interventions_per_task[mature]
    annual_operator_hours = (annual_interventions
                             * scn.operator_minutes_per_intervention / 60.0)
    annual_operator_cost = annual_operator_hours * scn.loaded_labor_rate_per_hour
    annual_platform_cost = scn.robots * scn.platform_cost_per_robot_month * 12
    annual_cost = annual_platform_cost + scn.support_cost_annual + annual_operator_cost
    annual_value = annual_completed * scn.value_per_completed
    annual_net = annual_value - annual_cost

    pilot_net = pilot_value - pilot_cost
    # Months of expansion run-rate net needed to repay a pilot deficit.
    payback_months = None
    if pilot_net < 0 and annual_net > 0:
        payback_months = -pilot_net / (annual_net / 12.0)
    elif pilot_net >= 0:
        payback_months = 0.0

    return {
        "scenario": scn.name,
        "robots": scn.robots,
        "scheduled_by_phase": scheduled,
        "completed_by_phase": completed,
        "scheduled_inspections": total_scheduled,
        "completed_inspections": total_completed,
        "completion_rate": total_completed / total_scheduled,
        "sla_rate": total_on_time / total_scheduled,
        "mature_completion_rate": scn.completion_rate[mature],
        "mature_sla_rate": scn.sla_rate[mature],
        "mature_interventions_per_task": scn.interventions_per_task[mature],
        "mature_operator_minutes_per_completed": (
            scn.interventions_per_task[mature]
            * scn.operator_minutes_per_intervention
            / scn.completion_rate[mature]),
        "interventions": total_interventions,
        "interventions_per_task": total_interventions / total_scheduled,
        "operator_minutes": operator_minutes,
        "operator_hours": operator_hours,
        "operator_fte": operator_fte,
        "operator_minutes_per_completed": operator_minutes / total_completed,
        "manual_hours_avoided": manual_hours_avoided,
        "pilot_value": pilot_value,
        "pilot_cost": pilot_cost,
        "pilot_net": pilot_net,
        "pilot_cost_per_completed": pilot_cost / total_completed,
        "pilot_break_even_value_per_completed": pilot_cost / total_completed,
        "pilot_break_even_completed": pilot_cost / scn.value_per_completed,
        "annual_scheduled": annual_scheduled,
        "annual_completed": annual_completed,
        "annual_value": annual_value,
        "annual_cost": annual_cost,
        "annual_net": annual_net,
        "run_rate_cost_per_completed": annual_cost / annual_completed,
        "run_rate_break_even_value_per_completed": annual_cost / annual_completed,
        "run_rate_break_even_completed_per_year": annual_cost / scn.value_per_completed,
        # Solve demand where annual value covers fixed platform/support
        # plus operator cost, which itself scales with demand.
        "run_rate_break_even_demand_per_day": (
            (annual_platform_cost + scn.support_cost_annual)
            / (scn.expansion_operating_days_per_year * scn.availability
               * (scn.completion_rate[mature] * scn.value_per_completed
                  - scn.interventions_per_task[mature]
                  * scn.operator_minutes_per_intervention / 60.0
                  * scn.loaded_labor_rate_per_hour))),
        "annual_operator_hours": annual_operator_hours,
        "annual_operator_fte": annual_operator_hours
        / (scn.expansion_operating_days_per_year * 8.0),
        "payback_months_after_expansion": payback_months,
        "findings_acted_rate": scn.findings_acted_rate,
    }


# --------------------------------------------------------------------------
# Monte Carlo layer
# --------------------------------------------------------------------------

DAY90_GATES = {
    "mature_completion_rate": (">=", 0.980),
    "mature_sla_rate": (">=", 0.900),
    "mature_interventions_per_task": ("<=", 0.150),
    "mature_operator_minutes_per_completed": ("<=", 1.50),
    "run_rate_cost_per_completed": ("<=", 12.00),
    "findings_acted_rate": (">=", 0.500),
}


def _trunc_normal(rng: random.Random, mu: float, sigma: float,
                  lo: float, hi: float) -> float:
    for _ in range(100):
        x = rng.gauss(mu, sigma)
        if lo <= x <= hi:
            return x
    return min(max(mu, lo), hi)


def draw_scenario(rng: random.Random, base: Scenario) -> Scenario:
    """Draw one Monte Carlo scenario around the base case.

    A shared latent site-difficulty factor correlates performance inputs:
    harder sites complete less, miss SLA more, and intervene more. Demand,
    value, and costs vary independently. Distributions are planning
    assumptions, documented in docs/pilot-economics-model.md.
    """
    difficulty = rng.gauss(0.0, 1.0)  # +1 = harder-than-expected site
    demand_mult = math.exp(rng.gauss(0.0, 0.16))
    completion, sla, interventions = {}, {}, {}
    for phase in OPERATING_PHASES:
        c = _trunc_normal(rng, base.completion_rate[phase] - 0.006 * difficulty,
                          0.008, 0.80, 0.999)
        completion[phase] = c
        sla[phase] = min(c, _trunc_normal(
            rng, base.sla_rate[phase] - 0.014 * difficulty, 0.020, 0.50, 0.999))
        interventions[phase] = base.interventions_per_task[phase] * math.exp(
            rng.gauss(0.10 * difficulty, 0.16))
    return replace(
        base,
        name="monte_carlo",
        demand_per_day={p: base.demand_per_day[p] * demand_mult
                        for p in OPERATING_PHASES},
        completion_rate=completion,
        sla_rate=sla,
        interventions_per_task=interventions,
        operator_minutes_per_intervention=base.operator_minutes_per_intervention
        * math.exp(rng.gauss(0.0, 0.18)),
        availability=_trunc_normal(rng, base.availability, 0.015, 0.85, 0.995),
        value_per_completed=_trunc_normal(rng, base.value_per_completed, 2.2, 7.0, 24.0),
        one_time_deployment_cost=base.one_time_deployment_cost
        * math.exp(rng.gauss(0.0, 0.14)),
        platform_cost_per_robot_month=base.platform_cost_per_robot_month
        * math.exp(rng.gauss(0.0, 0.08)),
        findings_acted_rate=_trunc_normal(rng, base.findings_acted_rate, 0.10, 0.15, 0.90),
    )


def _quantile(sorted_vals: list, q: float) -> float:
    if not sorted_vals:
        raise ValueError("empty sample")
    idx = min(len(sorted_vals) - 1, max(0, round(q * (len(sorted_vals) - 1))))
    return sorted_vals[idx]


def monte_carlo(n: int = 4000, seed: int = SEED) -> dict:
    rng = random.Random(seed)
    base = base_scenario()
    keys = ["completed_inspections", "completion_rate", "sla_rate",
            "interventions_per_task", "operator_minutes_per_completed",
            "operator_fte", "pilot_net", "pilot_cost_per_completed",
            "annual_net", "run_rate_cost_per_completed",
            "payback_months_after_expansion"]
    samples = {k: [] for k in keys}
    gate_pass = {g: 0 for g in DAY90_GATES}
    joint_pass = 0
    annual_net_positive = 0
    for _ in range(n):
        result = evaluate(draw_scenario(rng, base))
        for k in keys:
            v = result[k]
            if v is not None:
                samples[k].append(v)
        passed_all = True
        for gate, (op, threshold) in DAY90_GATES.items():
            ok = (result[gate] >= threshold if op == ">="
                  else result[gate] <= threshold)
            gate_pass[gate] += int(ok)
            passed_all = passed_all and ok
        joint_pass += int(passed_all)
        annual_net_positive += int(result["annual_net"] > 0)
    summary = {}
    for k, vals in samples.items():
        vals_sorted = sorted(vals)
        summary[k] = {
            "mean": statistics.fmean(vals),
            "p10": _quantile(vals_sorted, 0.10),
            "p50": _quantile(vals_sorted, 0.50),
            "p90": _quantile(vals_sorted, 0.90),
            "n": len(vals),
        }
    return {
        "n": n,
        "seed": seed,
        "summary": summary,
        "gate_pass_probability": {g: c / n for g, c in gate_pass.items()},
        "joint_gate_pass_probability": joint_pass / n,
        "annual_net_positive_probability": annual_net_positive / n,
        "gates": {g: {"operator": op, "threshold": t}
                  for g, (op, t) in DAY90_GATES.items()},
    }


# --------------------------------------------------------------------------
# Sensitivity (one-at-a-time tornado on expansion annual net)
# --------------------------------------------------------------------------

def sensitivity() -> list:
    base = base_scenario()
    base_net = evaluate(base)["annual_net"]

    def scaled(table, factor):
        return {p: v * factor for p, v in table.items()}

    variants = [
        ("Value per completed inspection", {"value_per_completed": base.value_per_completed * 0.8},
         {"value_per_completed": base.value_per_completed * 1.2}),
        ("Mature demand per day",
         {"demand_per_day": {**base.demand_per_day,
                             "limited_unattended": base.demand_per_day["limited_unattended"] * 0.8}},
         {"demand_per_day": {**base.demand_per_day,
                             "limited_unattended": base.demand_per_day["limited_unattended"] * 1.2}}),
        ("Platform cost per robot-month",
         {"platform_cost_per_robot_month": base.platform_cost_per_robot_month * 0.8},
         {"platform_cost_per_robot_month": base.platform_cost_per_robot_month * 1.2}),
        ("Interventions per task",
         {"interventions_per_task": scaled(base.interventions_per_task, 0.7)},
         {"interventions_per_task": scaled(base.interventions_per_task, 1.3)}),
        ("Operator minutes per intervention",
         {"operator_minutes_per_intervention": base.operator_minutes_per_intervention * 0.75},
         {"operator_minutes_per_intervention": base.operator_minutes_per_intervention * 1.25}),
        ("Mature completion rate",
         {"completion_rate": {**base.completion_rate, "limited_unattended": 0.955},
          "sla_rate": {**base.sla_rate, "limited_unattended": 0.900}},
         {"completion_rate": {**base.completion_rate, "limited_unattended": 0.995}}),
        ("Availability", {"availability": 0.92}, {"availability": 0.99}),
        ("Annual support cost", {"support_cost_annual": base.support_cost_annual * 0.75},
         {"support_cost_annual": base.support_cost_annual * 1.25}),
    ]
    rows = []
    for label, low_kw, high_kw in variants:
        low_net = evaluate(replace(base, **low_kw))["annual_net"]
        high_net = evaluate(replace(base, **high_kw))["annual_net"]
        rows.append({
            "driver": label,
            "downside_annual_net": min(low_net, high_net),
            "upside_annual_net": max(low_net, high_net),
            "base_annual_net": base_net,
            "swing": abs(high_net - low_net),
        })
    rows.sort(key=lambda r: r["swing"], reverse=True)
    return rows


# --------------------------------------------------------------------------
# Acceptance-test statistical readiness (precision planning, not inference)
# --------------------------------------------------------------------------

def n_for_proportion_precision(p: float, margin: float, z: float = 1.96) -> int:
    """Scheduled tasks needed to estimate a rate within +/- margin (95%)."""
    if not 0 < p < 1 or margin <= 0:
        raise ValueError("p in (0,1), margin > 0 required")
    return math.ceil(z * z * p * (1 - p) / (margin * margin))


def n_for_rate_relative_precision(rate: float, rel_margin: float,
                                  z: float = 1.96) -> int:
    """Tasks needed so a Poisson event rate is estimated within a relative
    margin. Required events = (z / rel_margin)^2; tasks = events / rate."""
    if rate <= 0 or rel_margin <= 0:
        raise ValueError("rate and rel_margin must be positive")
    events = (z / rel_margin) ** 2
    return math.ceil(events / rate)


def n_to_detect_drop(p_gate: float, p_bad: float, z_alpha: float = 1.645,
                     z_power: float = 0.842) -> int:
    """One-sided normal-approx sample size to detect a true rate of p_bad
    against a gate of p_gate with 80% power at 5% significance."""
    if not 0 < p_bad < p_gate < 1:
        raise ValueError("require 0 < p_bad < p_gate < 1")
    num = (z_alpha * math.sqrt(p_gate * (1 - p_gate))
           + z_power * math.sqrt(p_bad * (1 - p_bad))) ** 2
    return math.ceil(num / (p_gate - p_bad) ** 2)


def statistical_readiness() -> list:
    return [
        {"metric": "Mature completion rate", "planning_value": 0.987,
         "precision_target": "+/-1.0 pp",
         "tasks_required": n_for_proportion_precision(0.987, 0.010),
         "purpose": "Estimate Day 90 completion gate rate"},
        {"metric": "Mature completion rate", "planning_value": 0.987,
         "precision_target": "+/-0.5 pp",
         "tasks_required": n_for_proportion_precision(0.987, 0.005),
         "purpose": "Tighter gate evidence if expansion is contested"},
        {"metric": "On-time SLA rate", "planning_value": 0.927,
         "precision_target": "+/-2.0 pp",
         "tasks_required": n_for_proportion_precision(0.927, 0.020),
         "purpose": "Estimate SLA gate rate"},
        {"metric": "Interventions per task", "planning_value": 0.121,
         "precision_target": "+/-20% relative",
         "tasks_required": n_for_rate_relative_precision(0.121, 0.20),
         "purpose": "Estimate intervention burden (Poisson events)"},
        {"metric": "Interventions per task", "planning_value": 0.121,
         "precision_target": "+/-30% relative",
         "tasks_required": n_for_rate_relative_precision(0.121, 0.30),
         "purpose": "Minimum useful burden estimate per stratum"},
        {"metric": "Completion drop detection", "planning_value": 0.980,
         "precision_target": "Detect 95.0% vs 98.0% gate, 80% power",
         "tasks_required": n_to_detect_drop(0.980, 0.950),
         "purpose": "Stop/remediate rule sensitivity"},
    ]


if __name__ == "__main__":
    for name, factory in SCENARIOS.items():
        r = evaluate(factory())
        print(f"{name}: completed={r['completed_inspections']:.0f} "
              f"pilot_net=${r['pilot_net']:,.0f} "
              f"cost/completed=${r['pilot_cost_per_completed']:.2f} "
              f"annual_net=${r['annual_net']:,.0f} "
              f"run-rate cost/completed=${r['run_rate_cost_per_completed']:.2f}")
    mc = monte_carlo()
    print(f"MC n={mc['n']} joint gate pass={mc['joint_gate_pass_probability']:.1%} "
          f"P(annual net>0)={mc['annual_net_positive_probability']:.1%}")
