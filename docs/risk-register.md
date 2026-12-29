# Risk register

![Risk heat map](../media/v2/risk-heat-map.png)

Heat-map positions are pre-mitigation planning judgments used to prioritize
mitigations and gate evidence. They are not measured probabilities.
Machine-readable register: [`data/risk-register.csv`](../data/risk-register.csv).

| Risk | Impact | Likelihood | Mitigation | Owner | Trigger / early warning |
|---|---|---|---|---|---|
| Safety incident or unexplained near miss | Severe | Rare | Exclusion zones, supervised staging, stop-work authority, incident rehearsal | Safety lead | Any SEV 1 or unexplained near miss |
| Unattended operation before evidence | Severe | Unlikely | Written stage gates, approved operating envelope, safety veto | TPM | Commercial pressure to skip supervised phase |
| Inspection data not used in workflow | Major | Possible | Named data owner, workflow integration, findings-acted tracking | Sponsor | Reports delivered but unused for 2 weeks |
| Localization degrades in feature-poor areas | Major | Possible | Survey validation, confidence thresholds, relocalization procedure | Engineering | Localization interventions above ceiling |
| Champion leaves or priorities shift | Major | Unlikely | Sponsor + site lead + operator redundancy, documented decisions | Sponsor | Missed reviews, unowned actions |
| Site changes faster than mission updates | Moderate | Likely | Daily site-change check, route ownership, rapid mission update | TPM / site lead | Repeat blocked-route interventions |
| Change regression after software/parameter update | Moderate | Possible | One-variable tuning, acceptance rerun, rollback plan | Engineering | Failure rate rises after a change |
| Intervention labor cost hidden | Moderate | Possible | Operator minutes and cost per inspection tracked from Day 1 | TPM | Operator minutes rising while completion flat |
| Connectivity dead zones | Moderate | Possible | Network survey, store-and-forward, dead-zone operating rules | IT/security | Repeated delivery-latency breaches |
| Support depends on heroics | Moderate | Possible | Runbooks, on-call model, spares, restoration-time targets | Field operations | Mean time to restore above SLA |

## Risk review rhythm

The register is reviewed at every weekly operating meeting (triggers checked)
and formally at each gate (likelihood/impact rescored with evidence). A risk
whose trigger fires gets a corrective action with an owner and date in the
weekly report; it does not wait for the next gate.
