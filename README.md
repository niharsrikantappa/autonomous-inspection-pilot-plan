# 90-Day Autonomous Inspection Pilot Plan

A decision-grade operating system for deploying autonomous inspection robots
with a customer: staged operating envelopes, signed stage gates, a KPI
scorecard, an intervention taxonomy, a quantitative pilot-economics model,
and an honest Day 90 expand / remediate / narrow / stop decision.

> **The decision question:** Can autonomous inspection create repeatable
> customer value at an intervention rate, safety profile, and operating cost
> that justify expansion?

A successful demo does not answer that. This plan makes the pilot answer it
with evidence: safety behavior, mature-phase completion and SLA, intervention
burden, customer adoption, support readiness, and run-rate unit economics.

![90-day timeline and stage gates](media/v2/timeline-stage-gates.png)

## Headline model results (illustrative base case)

Three robots, one zone, demand ramping 36 → 64 → 84 inspections per operating
day across supervised, routine, and limited-unattended phases (56 operating
days). Mature-phase performance inputs mirror the companion simulator's
adaptive-policy planning values; they are assumptions, not field evidence.

| Metric | Base case | Day 90 gate |
|---|---:|---:|
| Mature completion | 98.7% | ≥ 98% |
| Mature on-time SLA | 92.7% | ≥ 90% |
| Interventions / task | 0.121 | ≤ 0.150 |
| Operator min / completed | 1.18 | ≤ 1.50 |
| Run-rate cost / completed | $10.69 | ≤ $12.00 |
| Findings acted on | 58% | ≥ 50% |
| Safety-critical incidents | 0 required | Absolute |

| Scenario | Completed (90d) | Pilot net | Expansion annual net | Run-rate $/completed | Payback |
|---|---:|---:|---:|---:|---:|
| Conservative | 2,369 | -$105,339 | -$100,993 | $18.42 | Never |
| **Base** | **3,430** | **-$61,693** | **$65,856** | **$10.69** | **11.2 mo** |
| Upside | 4,277 | -$22,584 | $223,758 | $7.80 | 1.2 mo |

The pilot nets negative in every scenario because it carries one-time
deployment cost. That is the point: **the pilot buys evidence; expansion must
earn the return.** Monte Carlo (4,000 draws, stated distributions) puts all
six measurable Day 90 gates passing together at **33.8%**, while expansion
annual net is positive in **86.6%** of draws. The binding constraints are
completion precision and run-rate cost, not intervention burden. A pilot can
be economically promising and still not earn expansion yet; that gap is what
remediate and narrow decisions are for.

![Pilot economics scenarios](media/v2/pilot-economics-scenarios.png)

![Day 90 gate pass probability](media/v2/gate-pass-probability.png)

## How the pilot runs

| Phase | Days | Envelope | Gate question |
|---|---|---|---|
| Discovery & readiness | 1-14 | No robot operation | Ready to supervise? |
| Supervised deployment | 15-30 | Operator present, lower-risk windows | Ready for routine ops? |
| Routine operations | 31-60 | Normal site variation, optimization | Ready for limited unattended? |
| Limited unattended + decision | 61-90 | Approved envelope, on-call operator | Expand / remediate / narrow / stop? |

Schedule pressure never overrides a failed safety or intervention gate.
Failing a gate means remediating inside the current envelope. New zones or
windows always restart at supervised operation.

![KPI tree](media/v2/kpi-tree.png)

![Sample operating scorecard](media/v2/operating-scorecard.png)

## What is in this repository

**Model and dashboard**
- [`src/pilot_model.py`](src/pilot_model.py) — scenario, Monte Carlo,
  sensitivity, break-even, and statistical-readiness model
- [`src/run_model.py`](src/run_model.py) — regenerates results, visuals, dashboard
- [`dashboard.html`](dashboard.html) — standalone pilot scorecard/scenario dashboard
- [`results/model/`](results/model/) — summary JSON, scenario/sensitivity/readiness CSVs
- [`docs/pilot-economics-model.md`](docs/pilot-economics-model.md) — assumptions and findings

**Operating system docs**
- [Stage gates and decision rights](docs/stage-gates.md)
- [Operating model and RACI](docs/operating-model.md)
- [KPI definitions and counting rules](docs/kpi-definitions.md)
- [Site readiness](docs/site-readiness.md)
- [Incident and escalation playbook](docs/incident-escalation-playbook.md)
- [Data and telemetry requirements](docs/data-telemetry-requirements.md)
- [Acceptance tests and statistical readiness](docs/acceptance-and-statistical-readiness.md)
- [Risk register](docs/risk-register.md)
- [Day 90 decision framework](docs/expansion-decision-framework.md)

**Copy-ready templates**
- [Site survey checklist](templates/site-survey-checklist.md) ·
  [Weekly operating review](templates/weekly-operating-review.md) ·
  [Incident report](templates/incident-report.md) ·
  [Gate decision memo](templates/gate-decision-memo.md) ·
  [Stakeholder update](templates/stakeholder-update.md) ·
  [Acceptance-test signoff](templates/acceptance-test-signoff.md)

**Data files:** [KPI definitions](data/kpi-definitions.csv) ·
[risk register](data/risk-register.csv) ·
[acceptance-test matrix](data/acceptance-test-matrix.csv)

**Executive PDF:** [`90_Day_Autonomous_Inspection_Pilot_Plan.pdf`](90_Day_Autonomous_Inspection_Pilot_Plan.pdf)
(7 pages, generated by `python3 make_pdf.py` from live model outputs)

## Run it

```bash
python3 src/run_model.py                 # model, visuals, dashboard (~3s)
python3 -m unittest discover -s tests -v # 15 tests
python3 make_pdf.py                      # 7-page executive PDF
```

Requirements: Python 3.10+, matplotlib for visuals/PDF. The model itself is
standard-library only and fully deterministic (seed 20261229).

## Scope and limitations

Illustrative planning model based on public autonomous-inspection concepts,
enterprise AI deployment experience, and companion simulation planning
inputs. No confidential customer information and no real customer deployment
is claimed. Demand, value per inspection, platform pricing, and Monte Carlo
distributions are explicit assumptions; a real pilot replaces them with
site-measured inputs before any expansion decision. Safety is treated as an
absolute stop rule and is deliberately excluded from gate probabilities.

## Portfolio sequence

1. [Autonomous Site Inspection Deployment Simulator](https://github.com/niharsrikantappa/autonomous-site-inspection-simulator): how autonomy missions fail, recover, and scale across a fleet.
2. **90-Day Autonomous Inspection Pilot Plan:** how to deploy with a customer and earn the expansion decision.
3. [Autonomy Telemetry and Incident Triage Analyzer](https://github.com/niharsrikantappa/autonomy-telemetry-incident-triage): how to diagnose operations and decide what to fix first.
