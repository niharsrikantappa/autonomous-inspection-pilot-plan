# Incident and escalation playbook

## Severity model

| Severity | Examples | Response | Restart rule |
|---|---|---|---|
| SEV 1 | Injury, contact/collision, unsafe robot behavior, security breach | Stop operation immediately; notify safety lead and sponsor; preserve logs/video; formal incident review | Safety-lead written approval only |
| SEV 2 | Robot stranded in active work area, repeated localization failure, inspection data loss | Operator response inside agreed SLA; TPM notified same day; corrective action before next unattended window | TPM + site lead agree |
| SEV 3 | Single blocked route, delayed inspection, recoverable connectivity loss | Remote triage; log intervention; weekly corrective-action review | Normal operations |
| SEV 4 | Cosmetic data issue, minor report delay, non-blocking defect | Backlog with owner and target date | Normal operations |

## First 15 minutes (SEV 1/2)

1. Make the area safe. Stop the robot; use physical emergency stop if needed.
2. Attend to people first. Site emergency procedures outrank robot recovery.
3. Notify: safety lead and site lead immediately (SEV 1), TPM same hour.
4. Preserve evidence before rebooting anything: logs, images/video, map and
   mission version, software/parameter version, operator notes.
5. Record the timeline while it is fresh using the
   [incident report template](../templates/incident-report.md).

## Intervention taxonomy

Every intervention is logged with: date/time, robot, mission, checkpoint,
location, trigger, responder and method (remote guidance, physical recovery,
route change, mission abort, customer action), minutes to restore, mission
impact (none, partial, delayed, aborted, safety event), root-cause owner
(engineering, field operations, customer site, network/IT, unknown),
corrective action and due date, and repeat-cause flag.

Trigger categories: blocked route / environment change, localization loss,
perception uncertainty, planning failure, connectivity loss, hardware fault,
battery/charging, customer process, safety stop, operator error, unknown.
"Unknown" is allowed once; a second unknown with the same signature becomes
an engineering investigation with a named owner.

The taxonomy exists because a single intervention rate cannot tell you
whether the fix belongs to autonomy software, site operations, customer
behavior, or support process. The companion
[telemetry and incident triage analyzer](https://github.com/niharsrikantappa/autonomy-telemetry-incident-triage)
turns these logs into Pareto, repeat-failure, and operator-burden analysis.

## Escalation paths

- **Operator to TPM:** any SEV 2, any repeat cause within 7 days, any
  intervention longer than 30 minutes.
- **TPM to engineering:** repeat cause with engineering ownership, SEV 1/2
  root cause, acceptance-test regression after a change.
- **TPM to sponsor:** gate risk, SEV 1, adoption stall, scope or envelope
  change request.
- **Anyone to safety lead:** any safety concern, at any time, without
  routing through the TPM.

## Rollback rules

- Software/parameter change followed by rising interventions or a failed
  acceptance rerun: roll back to the last known-good version, then diagnose.
- New zone or window showing materially worse stratified metrics: narrow the
  envelope back to the last proven scope; expansion is re-earned with data.
- Support response missing SLA twice in a week: pause unattended windows
  until staffing is fixed. Unattended operation without credible escalation
  is not unattended operation; it is unsupervised risk.
