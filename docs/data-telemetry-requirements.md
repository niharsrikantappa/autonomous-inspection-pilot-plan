# Data and telemetry requirements

If it is not logged, it did not happen; if it is logged without definitions,
it cannot be compared. These requirements make the scorecard, incident
taxonomy, and Day 90 decision auditable.

## Minimum event records

### Mission record (one per scheduled inspection)
Scheduled time, SLA deadline, checkpoint/zone, robot, mission and map
version, start/finish timestamps, status (completed, partial, failed,
aborted, cancelled-by-customer), delivery timestamp to customer system.

### Intervention record (one per intervention)
Timestamp, robot, mission, checkpoint, location, trigger category,
responder, method, minutes to restore, mission impact, root-cause owner,
corrective action, repeat-cause flag. See the
[playbook](incident-escalation-playbook.md) for the taxonomy.

### Robot health record (continuous or per shift)
Availability, battery/charging events, fault codes, software and parameter
versions, localization confidence summary, connectivity loss events and
duration, emergency-stop activations.

### Customer value record (weekly)
Reports delivered, median delivery latency, findings delivered, findings
acted on (customer-confirmed), active users, manual inspections displaced.

## Data quality rules

- Timestamps in one timezone with clock-sync checks; latency metrics are
  meaningless if robot and server clocks drift apart.
- Every record carries site, zone, robot, and version identifiers so results
  can be stratified and regressions attributed to changes.
- Missing-data rate is itself a KPI. A week with 20% missing intervention
  logs is a data-quality incident, not a good intervention week.
- Weekly audit: intervention log vs. robot telemetry (stops, recovery
  behaviors, operator sessions). Discrepancies are resolved in the operating
  review, in the open.

## Access, retention, security

- Role-based access agreed with customer IT/security at Gate 14; vendor
  remote access is logged and time-boxed.
- Retention period, data ownership, and deletion process documented before
  first mission. Inspection imagery may capture people; handling follows the
  customer's privacy and site rules.
- Store-and-forward for connectivity dead zones: no silent data loss, and
  delivery-latency breaches alert rather than accumulate quietly.

## Analysis path

Weekly scorecard from mission/intervention records; Pareto and repeat-cause
analysis with the companion
[telemetry and incident triage analyzer](https://github.com/niharsrikantappa/autonomy-telemetry-incident-triage);
gate evidence packs from stratified mature-phase data. Raw records are
retained so any gate number can be recomputed from source.
