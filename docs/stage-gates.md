# Stage gates and decision rights

Each phase earns the next operating envelope. A failed gate is not a schedule
problem to negotiate away; it is evidence that the current envelope is the
right one until the blocker is fixed.

![Timeline](../media/v2/timeline-stage-gates.png)

## Phase 0: Discovery and readiness (Days 1-14)

Goal: decide whether the site is ready for supervised robot operation.

- Confirm sponsor, site lead, safety lead, operator, IT/security, data owner.
- Define the business problem in customer terms and capture the manual
  baseline (frequency, labor hours, missed inspections, report latency).
- Complete the [site survey](../templates/site-survey-checklist.md): routes,
  checkpoints, docks, exclusion zones, pedestrian/vehicle flows, narrow
  passages, localization-challenging areas, connectivity dead zones.
- Agree definitions in writing: mission, checkpoint completion,
  partial-completion credit, intervention, retry budget, escalation window,
  abort criteria, SLA window.
- Safety review, emergency stop procedure, incident notification tree,
  operator training plan, data/security approval.

**Gate 14: ready for supervised pilot?** Go requires: named owners, approved
safety review, documented routes/exclusion zones, tested network and data
access, captured baseline, signed acceptance criteria, rehearsed incident
process. No-go examples: no accountable site owner, undefined operating
zone, no agreed intervention definition, customer expects unattended
operation before supervised validation.

## Phase 1: Supervised deployment (Days 15-30)

Goal: prove missions complete safely with an operator present.

- Configure missions; run the acceptance-test matrix
  ([design](acceptance-and-statistical-readiness.md)).
- Operate in lower-risk windows first; log every intervention with cause,
  duration, mission impact, and owner.
- Classify failures: perception, localization, planning, environment change,
  connectivity, hardware, customer process, operator error.
- Train customer operators; tune one variable at a time.

**Gate 30: ready for routine supervised operation?** Illustrative targets,
finalized with the customer at Gate 14: checkpoint completion at least 90%,
zero safety-critical incidents, 100% of interventions categorized, no open
SEV 1 defects, operators able to execute stop/recovery/escalation, reports
delivered inside the agreed window.

## Phase 2: Routine operations and optimization (Days 31-60)

Goal: prove repeatability under normal site variation.

- Expand windows/coverage only where data supports it; introduce normal site
  changes (moved materials, temporary barriers, shift changes).
- Trend completion, SLA, interventions per task and per operating hour,
  near misses, recovery success, availability, delivery latency, findings
  acted on, operator minutes, cost per completed inspection.
- Weekly review of the top three intervention causes with named owners.
- Test the support model: remote triage, field dispatch, spares, charging
  failures, after-hours escalation.

**Gate 60: ready for limited unattended operation?** Illustrative targets:
checkpoint completion at least 95% over the prior two weeks, intervention
rate at or below the agreed ceiling, proven recovery for blocked route /
localization loss / connectivity loss, no safety-critical incidents and no
unexplained near misses, remote monitoring staffed for the proposed window,
written sponsor approval of the unattended envelope. If the gate fails, stay
supervised and remediate.

## Phase 3: Limited unattended operation and decision (Days 61-90)

Goal: prove the operating model scales beyond a closely watched pilot.

- Unattended missions only inside the approved envelope, named operator on
  call with response-time targets.
- Compare supervised vs. unattended completion, SLA, and intervention
  patterns on a stratified basis (zone, shift, condition).
- Validate adoption without vendor prompting; complete support-readiness
  review (runbooks, spares, replacement process, update/rollback).
- Build the expansion case from the [pilot model](pilot-economics-model.md)
  with site-measured inputs replacing planning assumptions.

**Day 90 gates (illustrative base case):** zero safety-critical incidents
(absolute), mature completion at least 98%, on-time SLA at least 90%,
interventions per task at most 0.15, operator minutes per completed
inspection at most 1.5, run-rate cost per completed inspection at most $12,
findings acted on at least 50%. Decision: expand, extend and remediate,
narrow scope, or stop ([framework](expansion-decision-framework.md)).

## Gate evidence pack

Every gate review uses the same pack: scorecard vs. thresholds, safety log,
intervention Pareto with owners, acceptance-test results, changes since last
gate, risks and mitigations, economics update, and the specific decision
requested. Use the [gate decision memo template](../templates/gate-decision-memo.md).
