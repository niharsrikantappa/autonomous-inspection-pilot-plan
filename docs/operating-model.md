# Operating model and RACI

The pilot succeeds or fails on ownership clarity. Every workstream has one
accountable owner, and gate decisions have named decision rights before the
first robot moves.

## Roles

| Role | Owns |
|---|---|
| Customer sponsor | Business case, budget, expansion decision |
| Customer site lead | Site access, operating windows, layout-change communication |
| Customer safety lead | Safety case, exclusion zones, stop-work authority, restart approval |
| Customer operator / champion | Daily operation, first response, workflow adoption feedback |
| Customer IT/security | Network, identity, data retention, integration approval |
| Customer data owner | Report format, findings workflow, adoption measurement |
| Deployment TPM | Pilot plan, gates, metrics integrity, risk register, decision memos |
| Vendor engineering | Robot configuration, autonomy defects, software/parameter changes |
| Vendor field operations | Deployment, training, spares, field recovery, support runbooks |

## RACI

R = responsible (does the work), A = accountable (one per row),
C = consulted, I = informed.

| Workstream | Sponsor | Site lead | Safety lead | Operator | IT/security | Data owner | TPM | Engineering | Field ops |
|---|---|---|---|---|---|---|---|---|---|
| Objectives and success criteria | A | C | C | I | I | C | R | C | I |
| Site access and operating windows | I | A | C | R | I | I | R | I | R |
| Safety case and exclusion zones | I | R | A | C | I | I | R | C | R |
| Mission and checkpoint design | I | C | C | C | I | C | R | A | R |
| Network, identity, data security | I | I | I | I | A | C | R | C | I |
| Inspection output and workflow | I | C | I | C | C | A | R | C | I |
| Training and change management | A | R | C | R | I | C | R | I | R |
| Incident response (safety) | I | R | A | R | I | I | R | C | R |
| Incident response (operational) | I | C | I | R | C | I | A | C | R |
| Software/parameter changes | I | I | C | I | I | I | R | A | C |
| Gate decisions | A | C | A (safety) | I | C | C | R | C | C |
| Expansion recommendation | A | C | C | I | I | C | R | C | I |

Safety accountability is deliberately shared between the sponsor-level gate
decision and the safety lead: the sponsor cannot approve expansion over a
safety-lead objection, and the safety lead can stop operation at any time
without sponsor approval.

## Cadence

| Forum | Cadence | Purpose | Output |
|---|---|---|---|
| Daily standup | Days 15-21, then as needed | Blockers, hazards, today's windows | Action list |
| Operating review | Weekly | Scorecard, intervention causes, gate evidence | One-page report ([template](../templates/weekly-operating-review.md)) |
| Gate review | Days 14, 30, 60, 90 | Go / no-go / remediate decision | Signed gate memo ([template](../templates/gate-decision-memo.md)) |
| Incident review | Within 2 business days of SEV 1/2 | Root cause and corrective actions | Incident report ([template](../templates/incident-report.md)) |
| Stakeholder update | Biweekly | Sponsor-level status and decisions needed | Update ([template](../templates/stakeholder-update.md)) |

## Decision rights

- **Stop operation:** anyone, immediately, for a safety concern. Restart
  requires safety-lead approval after a SEV 1.
- **Change routes, checkpoints, or operating windows:** TPM with site-lead
  agreement; safety lead consulted if the envelope changes.
- **Change software or parameters:** engineering accountable; TPM schedules
  acceptance-matrix rerun and rollback plan before the change ships.
- **Advance a phase:** gate review only. No phase advances on verbal approval.
- **Expand, remediate, narrow, or stop at Day 90:** sponsor decides on the
  TPM recommendation, subject to the safety veto above.

## Change control

One variable at a time. Every material change (map, mission, software,
parameter, staffing) is logged with date, owner, expected effect, and the
acceptance tests rerun. If intervention rate rises after a change, the
default action is rollback first, diagnosis second.
