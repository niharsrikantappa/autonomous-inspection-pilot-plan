# Pilot economics model

A quantitative planning model for the 90-day pilot and the expansion run
rate. Code: [`src/pilot_model.py`](../src/pilot_model.py); regenerate all
outputs, charts, and the dashboard with `python3 src/run_model.py`
(about 3 seconds; 4,000 Monte Carlo draws, seed 20261229).

**Every input is an illustrative planning assumption.** Mature-phase base
inputs (98.7% completion, 92.7% SLA, 0.121 interventions/task, about 1.18
operator minutes per completed inspection, three-robot fleet) mirror the
adaptive-policy planning values from the companion
[deployment simulator](https://github.com/niharsrikantappa/autonomous-site-inspection-simulator).
They are not field evidence and not a forecast for any specific site. The
model's job is to make assumptions explicit and show which ones the Day 90
decision actually depends on.

## Definitions

- One **inspection** is one scheduled checkpoint inspection task producing a
  customer-usable record.
- **Pilot economics** include one-time deployment cost. The pilot is a paid
  learning investment and is expected to net negative.
- **Expansion run rate** annualizes the mature envelope (250 operating days)
  excluding one-time pilot cost. The Day 90 decision turns on the run rate
  plus safety, adoption, and support evidence.

## Base-case assumptions

| Input | Base value |
|---|---|
| Fleet | 3 robots (simulator capacity knee for this workload class) |
| Demand ramp (inspections/operating day) | 36 supervised, 64 routine, 84 mature |
| Operating days | 12 + 22 + 22 = 56 of 90 calendar days |
| Completion by phase | 92.0% / 96.0% / 98.7% |
| SLA by phase | 76.0% / 87.0% / 92.7% |
| Interventions per task by phase | 0.190 / 0.145 / 0.121 |
| Operator minutes per intervention | 9.6 (triage, recovery, logging) |
| Availability | 96% of scheduled windows |
| Value per completed inspection | $14 (12 manual minutes at $50/h loaded, plus timeliness/audit value) |
| One-time deployment cost | $38,000 |
| Platform cost | $4,200 per robot-month |
| Supervision + support (pilot) | $18,000 + $12,000 |
| Support (expansion year) | $42,000 |
| Findings acted on | 58% |

Conservative and upside scenarios vary demand, performance, intervention
burden, value, and costs together; full inputs are in
[`results/model/summary.json`](../results/model/summary.json).

## Scenario results

![Scenario economics](../media/v2/pilot-economics-scenarios.png)

| Scenario | Completed (90d) | Pilot net | Pilot $/completed | Expansion annual net | Run-rate $/completed | Payback after expansion |
|---|---:|---:|---:|---:|---:|---:|
| Conservative | 2,369 | -$105,339 | $55.46 | -$100,993 | $18.42 | Never at these inputs |
| Base | 3,430 | -$61,693 | $31.99 | $65,856 | $10.69 | 11.2 months |
| Upside | 4,277 | -$22,584 | $22.28 | $223,758 | $7.80 | 1.2 months |

Base-case detail: 3,540 scheduled inspections, 96.9% overall completion,
489 interventions, 78.3 operator hours (0.17 FTE over operating days), 686
manual hours avoided. Break-evens at base inputs: run-rate value of
$10.69 per completed inspection, 15,194 completed inspections per year, or
62.6 scheduled inspections per operating day at mature performance. The
pilot itself would need $31.99 of value per completed inspection to break
even in 90 days, which is precisely why pilot break-even is the wrong gate.

## Monte Carlo

4,000 draws around the base case. A shared latent site-difficulty factor
correlates completion, SLA, and intervention rate (harder sites do worse on
all three); demand, value, operator minutes, availability, costs, and
adoption vary per documented distributions in the code.

![Gate pass probability](../media/v2/gate-pass-probability.png)

- All six measurable Day 90 gates pass together in **33.8%** of draws.
- Expansion annual net is positive in **86.6%** of draws
  (P10 -$8,189, median $62,417, P90 $152,052).
- Binding gates: completion at least 98% (74.6% pass) and run-rate cost at
  most $12 (75.1%). Intervention burden is comparatively comfortable
  (87.8%). Pilot evidence and commercial terms should focus where the
  probability mass actually is.
- Safety is excluded from the probability model by design: it is an
  absolute stop rule, not a tradeable gate.

The gap between 86.6% (economics positive) and 33.8% (all gates pass) is
the honest headline: a pilot can be economically promising and still not
earn expansion until completion precision, cost, or adoption evidence
improves. That is what remediate and narrow decisions are for.

## Sensitivity

![Tornado](../media/v2/sensitivity-tornado.png)

One-at-a-time variants on expansion annual net (base $65,856): value per
inspection swings $111k, mature demand $104k, platform cost $60k. Support
cost, availability, intervention rate, completion, and operator minutes each
swing $10k-$21k. Implication: negotiating demand commitment, value
definition, and platform pricing matters more to the expansion case than
squeezing intervention minutes, while intervention burden still governs
staffing credibility and customer trust.

## Limitations

- Demand is stationary within each phase; no seasonality, learning curve
  beyond the phase ramp, or multi-site effects.
- Value per inspection is a single blended figure; real value varies by
  checkpoint type and finding severity.
- Distributions are planning judgments, not fitted field data. Replace them
  with site-measured inputs before any real expansion decision.
- No financing, tax, residual-value, or contract-structure modeling.
