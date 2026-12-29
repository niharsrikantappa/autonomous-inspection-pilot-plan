# 90-Day Autonomous Inspection Pilot Plan

A deployment framework for planning, governing, measuring, and scaling autonomous inspection robots in dynamic construction and industrial environments.

The plan stages a customer pilot from discovery and site readiness through supervised deployment, routine operations, limited unattended operation, and a Day 90 expansion decision. It defines stage gates, KPIs, acceptance tests, escalation paths, stakeholder ownership, and the evidence required to expand, remediate, narrow, or stop.

## Scope

This is an illustrative planning model based on public autonomous inspection concepts and enterprise AI implementation experience. It does not use confidential customer information.

## Portfolio sequence

1. [Autonomous Site Inspection Deployment Simulator](https://github.com/niharsrikantappa/autonomous-site-inspection-simulator): how autonomy missions fail and recover.
2. **90-Day Autonomous Inspection Pilot Plan:** how to deploy with a customer.
3. [Autonomy Telemetry and Incident Triage Analyzer](https://github.com/niharsrikantappa/autonomy-telemetry-incident-triage): how to diagnose operations and decide what to fix first.

## Executive summary

The pilot is designed to answer one question by Day 90:

> Can autonomous inspection create repeatable customer value at an intervention rate, safety profile, and operating cost that justify expansion?

A successful demo is not enough. The pilot therefore stages deployment from site readiness, to supervised missions, to limited unattended operation, with explicit go/no-go gates at each stage. Expansion is earned through measured mission completion, intervention rate, safety behavior, data quality, customer adoption, and unit economics.

## Pilot objectives

1. Validate that autonomous inspection can complete agreed missions in the customer's real operating environment.
2. Measure operator interventions per mission and per operating hour.
3. Prove safe behavior around people, vehicles, changing layouts, blocked routes, and connectivity loss.
4. Deliver inspection data customers actually use in their workflow.
5. Establish the support, escalation, and incident-response model required for scale.
6. Produce a Day 90 expansion, remediation, or stop recommendation supported by data.

## Illustrative pilot scope

- One customer site
- One defined inspection zone
- Five to ten recurring inspection checkpoints or routes
- One to three robots, depending on site size and operating window
- Supervised operation first, then limited unattended operation only after gate approval
- Daily inspection missions during agreed operating windows
- Weekly customer operating review
- Formal gates on Days 14, 30, 60, and 90

The exact robot count, routes, and operating hours should be set during discovery. The plan deliberately avoids promising unattended operation before site behavior is understood.

## Stakeholders and RACI

| Workstream | Customer sponsor | Customer site lead | Customer safety lead | Deployment TPM | Vendor engineering | Vendor field operations | Customer IT/security |
|---|---|---|---|---|---|---|---|
| Business objectives and success criteria | Accountable | Consulted | Consulted | Responsible | Consulted | Consulted | Informed |
| Site access and operating windows | Informed | Accountable | Consulted | Responsible | Informed | Responsible | Informed |
| Safety case and exclusion zones | Accountable | Responsible | Accountable | Responsible | Consulted | Responsible | Informed |
| Robot configuration and mission design | Informed | Consulted | Consulted | Responsible | Accountable | Responsible | Informed |
| Network, identity, and data security | Informed | Informed | Informed | Responsible | Consulted | Informed | Accountable |
| Training and change management | Accountable | Responsible | Consulted | Responsible | Informed | Responsible | Informed |
| Incident response | Informed | Responsible | Accountable for safety events | Responsible | Consulted | Responsible | Consulted |
| Gate decisions | Accountable | Consulted | Accountable for safety gate | Responsible | Consulted | Consulted | Consulted |
| Expansion recommendation | Accountable | Consulted | Consulted | Responsible | Consulted | Consulted | Informed |

## 90-day plan

### Phase 0: Discovery and readiness, Days 1 to 14

**Goal:** Decide whether the site is ready for supervised robot operation.

Key work:

- Confirm customer sponsor, site lead, safety lead, IT/security contact, and daily operator.
- Define the business problem in customer terms: inspection frequency, labor hours, missed inspections, safety exposure, data latency, or audit quality.
- Walk the site and complete the site survey checklist.
- Map inspection routes, checkpoints, charging or docking locations, exclusion zones, pedestrian flows, vehicle routes, and temporary hazards.
- Identify narrow passages, stairs, ramps, thresholds, reflective surfaces, dust, lighting variation, weather exposure, and network dead zones.
- Confirm data requirements: images, maps, measurements, timestamps, location confidence, retention, access controls, and integration into customer systems.
- Agree mission definitions, partial-completion credit, intervention definitions, retry budgets, escalation windows, and abort criteria.
- Complete safety review, emergency stop procedure, incident notification tree, and operator training plan.
- Establish baseline metrics from the current manual process.

**Day 14 gate: Ready for supervised pilot?**

Go criteria:

- Sponsor and site owner named
- Safety review approved
- Routes and exclusion zones documented
- Network and data access tested
- Baseline metrics captured
- Acceptance criteria signed off
- Incident and escalation process rehearsed

No-go examples:

- No accountable site owner
- Unsafe or undefined operating zone
- No agreed intervention definition
- No data owner or security approval
- Customer expects unattended operation before supervised validation

### Phase 1: Supervised deployment, Days 15 to 30

**Goal:** Prove the robot can complete missions safely with an operator present.

Key work:

- Configure missions and checkpoints.
- Run acceptance tests: normal route, blocked route, moving obstacle, poor localization, unreachable checkpoint, connectivity loss, low battery, and emergency stop.
- Operate during lower-risk windows first.
- Log every intervention with cause, duration, mission impact, and owner.
- Separate failures into perception, localization, planning, environment change, connectivity, hardware, customer process, and operator error.
- Hold daily standups during the first week, then move to twice-weekly operating reviews.
- Tune one variable at a time and rerun the acceptance matrix after material changes.
- Train customer operators and site champions.

**Day 30 gate: Ready for routine supervised operation?**

Illustrative targets, to be finalized with the customer:

- At least 90% checkpoint completion across scheduled missions
- Zero safety-critical incidents
- Intervention causes categorized for 100% of events
- No unresolved severity-one defects
- Customer operators trained and able to execute stop, recovery, and escalation procedures
- Inspection outputs delivered within the agreed time window

### Phase 2: Routine operations and optimization, Days 31 to 60

**Goal:** Prove repeatability under normal site variation.

Key work:

- Expand operating windows and route coverage only where data supports it.
- Introduce normal site changes: moved materials, temporary barriers, new equipment, altered pedestrian patterns, and shift changes.
- Trend interventions per mission, interventions per operating hour, mission completion, checkpoint completion, near misses, recovery success, and data delivery latency.
- Review the top three intervention causes weekly and assign engineering, operations, or customer-process owners.
- Measure customer usage: reports opened, findings acted on, repeat inspections avoided, and manual hours displaced.
- Test support model: remote triage, field dispatch, spare parts, battery or charging failures, and after-hours escalation.
- Begin unit-economics tracking: operator minutes per mission, support tickets per robot-week, robot utilization, and cost per completed inspection.

**Day 60 gate: Ready for limited unattended operation?**

Illustrative targets:

- At least 95% checkpoint completion over the prior two weeks
- Intervention rate at or below the agreed ceiling
- Recovery behavior proven for blocked route, localization loss, and connectivity loss
- No safety-critical incidents and no unexplained near misses
- Remote monitoring and escalation staffed for the proposed unattended window
- Customer sponsor approves the unattended operating envelope in writing

If the gate fails, the correct decision is to remain supervised and remediate. Schedule pressure does not override the safety or intervention evidence.

### Phase 3: Limited unattended operation and expansion decision, Days 61 to 90

**Goal:** Prove the operating model can scale beyond a closely watched pilot.

Key work:

- Run limited unattended missions inside the approved envelope.
- Keep a named operator on call with response-time targets.
- Compare supervised and unattended intervention rates, completion rates, and incident patterns.
- Validate data quality and customer workflow adoption without vendor staff prompting usage.
- Complete a support readiness review: runbooks, spare parts, replacement robot process, software update process, and rollback plan.
- Build the expansion business case: additional zones, robots, operating hours, expected inspection volume, staffing model, and cost per inspection.
- Present Day 90 recommendation: expand, extend remediation, narrow scope, or stop.

**Day 90 success criteria:**

- Customer value is measurable against the manual baseline.
- Safety behavior is proven inside the approved envelope.
- Intervention rate supports the staffing and margin model.
- Customer users rely on the inspection output in normal workflow.
- Support and escalation processes work without heroics.
- Expansion scope, price, and operating responsibilities are clear.

## KPI framework

| Category | Metric | Why it matters |
|---|---|---|
| Mission outcome | Mission success rate | Shows whether the full job completed |
| Mission outcome | Checkpoint completion rate | Credits useful partial completion without hiding failures |
| Autonomy quality | Interventions per mission | Core deployment-economics metric |
| Autonomy quality | Interventions per operating hour | Allows comparison across route lengths |
| Autonomy quality | Recovery success rate | Shows whether the robot handles common failures without help |
| Safety | Safety-critical incidents | Absolute gate metric |
| Safety | Near misses | Leading indicator before harm occurs |
| Reliability | Robot availability | Measures uptime during scheduled windows |
| Reliability | Mean time to restore | Shows support responsiveness |
| Data value | Inspection delivery latency | Determines whether data arrives while still useful |
| Data value | Findings acted on | Connects robot output to customer decisions |
| Adoption | Active customer users | Shows workflow integration, not just technical delivery |
| Economics | Operator minutes per completed inspection | Drives staffing cost |
| Economics | Cost per completed inspection | Expansion and pricing input |
| Customer health | Sponsor confidence and renewal intent | Captures trust that metrics alone may miss |

## Intervention taxonomy

Every intervention should be logged with:

- Date, time, robot, mission, checkpoint, and location
- Trigger: blocked route, localization loss, perception uncertainty, planning failure, connectivity, hardware, battery, customer process, safety stop, or other
- Who intervened and how: remote guidance, physical recovery, route change, mission abort, or customer action
- Minutes to restore
- Mission impact: no impact, partial completion, delayed completion, aborted mission, or safety event
- Root cause owner: engineering, field operations, customer site, network/IT, or unknown
- Corrective action and due date
- Whether the same cause has occurred before

The taxonomy prevents a common pilot failure: reporting a single intervention rate without knowing whether the fix belongs to autonomy software, site operations, customer behavior, or support process.

## Escalation model

| Severity | Example | Response |
|---|---|---|
| SEV 1 | Injury, collision, unsafe robot behavior, security breach | Stop operation, notify safety lead and sponsor immediately, preserve logs, formal incident review before restart |
| SEV 2 | Robot stranded in active work area, repeated localization failure, data loss | Operator response within agreed SLA, TPM notified same day, corrective action before next unattended window |
| SEV 3 | Single blocked route, delayed inspection, recoverable connectivity loss | Remote triage, log intervention, review in weekly operating meeting |
| SEV 4 | Cosmetic data issue, minor report delay, non-blocking defect | Backlog with owner and target date |

## Acceptance test matrix

Before routine operation, run and document:

1. Normal route completion
2. Blocked corridor or doorway
3. Moving worker or vehicle crossing
4. Poor initial localization
5. Unreachable checkpoint
6. Connectivity loss and reconnection
7. Low battery and return-to-dock behavior
8. Emergency stop and restart procedure
9. Changed site layout since prior map or mission definition
10. Data delivery failure and retry

Each test needs a pass threshold, expected robot behavior, operator action, evidence captured, and retest rule after changes.

## Weekly customer operating review

Agenda:

1. Safety: incidents, near misses, new hazards
2. Mission outcomes: scheduled, completed, partial, aborted
3. Interventions: rate, top causes, repeat causes, minutes consumed
4. Data value: inspections delivered, findings acted on, workflow adoption
5. Reliability: availability, defects, support tickets, restoration time
6. Changes: site layout, routes, software, parameters, staffing
7. Decisions needed: gate readiness, scope changes, customer actions
8. Next week: operating windows, tests, owners, due dates

The weekly report should fit on one page, with detail available in the dashboard.

## Risks and mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Site changes faster than missions are updated | Blocked routes and interventions | Daily site-change check, route ownership, rapid mission update process |
| Localization degrades in repetitive or feature-poor areas | Stops, wrong location data, safety risk | Localization validation during survey, confidence thresholds, relocalization procedure |
| Customer expects unattended operation too early | Safety and trust risk | Written stage gates and approved operating envelope |
| Intervention rate hides labor cost | Pilot succeeds technically but fails economically | Track operator minutes and cost per completed inspection from Day 1 |
| Inspection data does not enter customer workflow | Low adoption and weak renewal case | Name data owner, integrate report delivery, track findings acted on |
| Connectivity dead zones | Delayed data and remote support failure | Network survey, store-and-forward behavior, dead-zone operating rules |
| Safety incident or near miss | Harm, shutdown, loss of trust | Exclusion zones, supervised staging, incident rehearsal, stop-work authority |
| Software or parameter change creates regression | Repeat failures after apparent progress | One-variable tuning, acceptance matrix rerun, rollback plan |
| Customer champion leaves or site priorities change | Pilot stalls | Sponsor plus site lead plus operator champion, documented decisions |
| Support depends on individual heroics | Cannot scale | Runbooks, on-call model, spare parts, restoration-time targets |

## Day 90 recommendation framework

**Expand** when safety, intervention rate, customer value, adoption, and unit economics all meet agreed thresholds.

**Extend and remediate** when customer value is clear but one measurable blocker remains, such as a repeat localization failure or support response gap.

**Narrow scope** when the robot works in part of the site or during certain windows but not across the full proposed envelope.

**Stop** when safety cannot be assured, intervention economics do not work, the customer does not use the output, or the site cannot support the operating model.

A credible TPM should be willing to recommend narrowing or stopping. Protecting the customer from a weak expansion is part of earning the larger deployment.

## What this project demonstrates

- Customer discovery and success-criteria design
- Cross-functional program planning without direct authority
- Safety and readiness gating
- Acceptance testing and failure taxonomy
- Intervention-rate and unit-economics thinking
- Stakeholder communication and executive reporting
- Escalation, incident, and rollback planning
- Honest expansion decisions based on evidence

## Companion files

- `templates/site-survey-checklist.md`
- `templates/weekly-operating-review.md`
- `templates/incident-report.md`
- `data/kpi-definitions.csv`
- `data/risk-register.csv`
- `data/acceptance-test-matrix.csv`
## Generated PDF

Run `python3 make_pdf.py` to generate the four-page pilot-plan PDF locally.
