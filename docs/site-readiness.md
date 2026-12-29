# Site readiness

Readiness is a Gate 14 deliverable, not a first-week discovery exercise.
The full checklist is in
[`templates/site-survey-checklist.md`](../templates/site-survey-checklist.md);
this document explains what "ready" means and why.

## Readiness dimensions

### People
Sponsor, site lead, safety lead, daily operator, IT/security contact, and
data owner are named individuals, not teams. Operating windows and blackout
periods are confirmed against the site's real calendar (shift changes,
deliveries, maintenance shutdowns), not the sales calendar.

### Baseline
The manual process is measured before robots arrive: inspection frequency,
labor minutes per cycle, missed/delayed inspections, safety exposure, time
from inspection to usable report, and which decisions the data drives.
Without a baseline, Day 90 value claims are unfalsifiable.

### Routes and environment
Checkpoints, docks, exclusion zones, pedestrian flows, and vehicle routes
are mapped. The narrowest passage is measured, not estimated. Thresholds,
ramps, reflective surfaces, dust, lighting variation, floor conditions, and
temporary-storage patterns are documented. Localization-challenging areas
(repetitive racking, feature-poor corridors) are identified during the
survey, while route changes are still cheap.

### Connectivity and data
Network coverage is tested on the actual route, dead zones mapped, and
store-and-forward behavior agreed. Identity, access, retention, report
format, delivery channel, and customer-system integration are approved by
IT/security and the data owner before Day 15.

### Safety and operations
Emergency stop, stop-work authority, incident notification tree, recovery
procedure, PPE/access requirements, charging and maintenance ownership, and
spare-parts process are documented and rehearsed. The rehearsal matters:
an untested notification tree is a hypothesis.

### Acceptance criteria
Mission success, partial-completion credit, intervention definition, retry
budget, escalation window, abort criteria, and gate thresholds are signed
off. See [KPI definitions](kpi-definitions.md) and
[acceptance design](acceptance-and-statistical-readiness.md).

## Readiness scoring

Each dimension is scored Red / Yellow / Green at Gate 14:

- **Green:** evidence complete; proceed.
- **Yellow:** gap with a named owner and a fix date inside the supervised
  phase; proceed supervised only, with the gap tracked as a gate risk.
- **Red:** safety, ownership, or data-approval gap; do not start. A red
  dimension cannot be averaged away by green elsewhere.

## Common readiness failures

- Routes designed from drawings instead of a walked survey.
- Baseline skipped because "everyone knows" the manual cost.
- Data owner unnamed, so reports land in an inbox nobody owns.
- Connectivity tested in the office, not at the far checkpoint.
- Unattended expectations set commercially before supervised evidence exists.
