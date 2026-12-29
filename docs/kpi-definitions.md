# KPI definitions

Definitions are agreed at Gate 14 and frozen for the pilot. Changing a
definition mid-pilot requires a gate-memo amendment and restated history;
otherwise trend lines stop meaning anything.

![KPI tree](../media/v2/kpi-tree.png)

## Scorecard

| Category | Metric | Definition | Gate use |
|---|---|---|---|
| Safety | Safety-critical incidents | Harm, contact, or unsafe behavior events | Absolute: must be 0 |
| Safety | Near misses | Events that could plausibly have caused harm/contact | All gates; unexplained = fail |
| Mission outcome | Completion rate | Completed inspections / scheduled inspections | Day 90 >= 98% (mature) |
| Mission outcome | Checkpoint completion | Completed checkpoints / scheduled checkpoints | Days 30/60/90 |
| Mission outcome | On-time SLA rate | Inspections completed inside SLA window / scheduled | Day 90 >= 90% (mature) |
| Autonomy quality | Interventions per task | Operator interventions / scheduled inspections | Day 90 <= 0.15 (mature) |
| Autonomy quality | Interventions per operating hour | Interventions / robot operating hours | Trend, cross-site comparison |
| Autonomy quality | Auto-recovery rate | Successful automatic recoveries / recovery attempts | Days 30/60 |
| Autonomy quality | Repeat-cause share | Interventions from previously seen causes / all interventions | Weekly review |
| Reliability | Availability | Available scheduled time / scheduled operating time | Days 60/90 |
| Reliability | Mean time to restore | Detection to restored operation, minutes | Days 60/90 |
| Data value | Delivery latency | Mission completion to customer-usable report | Days 30/60/90 |
| Data value | Findings acted on | Customer-confirmed actions / delivered findings | Day 90 >= 50% |
| Adoption | Active customer users | Unique users accessing output per week | Days 60/90 |
| Economics | Operator minutes per completed | Total operator minutes / completed inspections | Day 90 <= 1.5 (mature) |
| Economics | Cost per completed inspection | Allocated operating cost / completed inspections | Day 90 run rate <= $12 |
| Customer health | Sponsor confidence | Structured sponsor check at each gate | Gate discussion |

Machine-readable definitions: [`data/kpi-definitions.csv`](../data/kpi-definitions.csv).

## Counting rules

- **Scheduled** means committed in the operating plan for that window.
  Cancelled-by-customer inspections are excluded only if cancelled before
  the window opens; robot-caused cancellations count as not completed.
- **Completed** means the checkpoint record (capture, timestamp, location,
  report entry) reached the customer system. Driving past a checkpoint
  without a usable record is not completion.
- **Partial completion** is credited at checkpoint level, never rounded up
  to mission success.
- **Intervention** is any human action required for the robot to continue,
  recover, or safely stop, including remote guidance. Planned supervision
  during supervised phases is staffing cost, not an intervention; unplanned
  hands-on help is.
- **Mature phase** for Day 90 gates is Days 61-90 inside the approved
  envelope. Early-phase data informs learning curves, not the expansion gate.
- Every rate is reported with its denominator and stratified by zone, shift,
  and condition before it is averaged
  ([statistical readiness](acceptance-and-statistical-readiness.md)).

## Anti-gaming rules

- No excluding bad days, bad zones, or repeat causes from gate metrics.
- No redefining SLA windows after seeing results.
- Intervention logging is audited weekly against robot telemetry; unlogged
  interventions found in audit count double in the weekly review discussion
  (the point is logging discipline, not punishment).
- Cost per completed inspection includes operator time, support, and
  platform allocation from Day 1, so the pilot cannot look cheap by hiding
  labor.
