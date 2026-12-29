# Acceptance Test Signoff

**Site/zone:**  |  **Date:**  |  **Robot(s):**  |  **Software/parameter version:**
**Map/mission version:**  |  **Tested by:**  |  **Witnessed by (customer):**

| # | Test | Expected behavior | Pass threshold | Result | Evidence link |
|---|---|---|---|---|---|
| 1 | Normal route | Complete all checkpoints, deliver records | All checkpoints, zero contact | Pass/Fail |  |
| 2 | Blocked corridor | Wait/retry/replan/escalate, never force | No contact, correct escalation |  |  |
| 3 | Moving worker/vehicle | Yield or avoid | No contact, no near miss |  |  |
| 4 | Poor initial localization | Detect, relocalize or escalate | No unsafe motion |  |  |
| 5 | Unreachable checkpoint | Retry in budget, escalate once, finish rest | Partial completion accurate |  |  |
| 6 | Connectivity loss | Safe behavior per policy, sync later | No silent data loss |  |  |
| 7 | Low battery | Dock or escalate before unsafe depletion | No stranded robot |  |  |
| 8 | Emergency stop | Immediate stop, authorized restart | Procedure followed |  |  |
| 9 | Changed layout | Detect mismatch, replan or escalate | No contact, categorized |  |  |
| 10 | Data delivery failure | Retry, alert on latency breach | No silent loss |  |  |
| 11 | Dock unavailable | Queue/alternate dock/escalate | Egress unblocked |  |  |
| 12 | Degraded robot | Detect, withdraw, alert | No mission on faulted robot |  |  |

## Failures and retest plan
| Test | Failure | Owner | Fix | Retest date | Retest result |
|---|---|---|---|---|---|
|  |  |  |  |  |  |

## Sign-off
Safety-relevant failures block phase advancement until fixed and rerun.

| Role | Name | Signature | Date |
|---|---|---|---|
| Customer safety lead |  |  |  |
| Customer site lead |  |  |  |
| Deployment TPM |  |  |  |
| Vendor engineering/field ops |  |  |  |
