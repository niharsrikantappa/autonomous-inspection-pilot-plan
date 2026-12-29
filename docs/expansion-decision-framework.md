# Day 90 decision framework: expand, remediate, narrow, or stop

The pilot exists to make this decision well, including when the answer is no.
A credible deployment lead protects the customer from a weak expansion; that
is part of earning the larger deployment later.

## Decision table

| Decision | Evidence pattern | Next step |
|---|---|---|
| **Expand** | Safety clean; mature completion, SLA, intervention, operator-burden, and run-rate cost gates met; findings acted on; support model proven without heroics | Expansion scope, price, staffing, and envelope agreed; new zones enter at supervised phase, not unattended |
| **Extend and remediate** | Customer value clear, but one measurable blocker remains (repeat localization failure, support response gap, adoption stall with a credible fix) | Time-boxed remediation (typically 30-45 days) with a single named blocker, owner, success threshold, and re-decision date |
| **Narrow scope** | Robot works in part of the site, certain windows, or certain checkpoint types, but not across the proposed envelope | Redefine envelope to the proven subset; reprice on narrowed economics; revisit expansion only with new evidence |
| **Stop** | Safety cannot be assured, intervention economics do not work at any credible demand/value, customer does not use the output, or site cannot support the operating model | Orderly wind-down, data handover, lessons-learned review; no sunk-cost escalation |

## Rules that keep the decision honest

1. **Safety veto.** Any safety-critical incident without a closed root cause
   and corrective action blocks expansion regardless of other metrics.
2. **Mature-phase evidence.** Gates are judged on Days 61-90 stratified data
   with denominators shown, not whole-pilot averages that dilute or flatter.
3. **Run-rate economics, measured inputs.** The expansion case uses the
   [pilot model](pilot-economics-model.md) with site-measured demand,
   completion, intervention, operator-minute, and value inputs replacing
   planning assumptions. Pilot sunk cost is excluded from the expansion
   decision and reported separately as learning investment.
4. **Adoption is evidence, not enthusiasm.** Findings acted on and active
   users count; sponsor optimism without workflow usage does not.
5. **No silent scope creep.** Expansion into new zones/windows restarts at
   supervised operation for that scope. Proven envelope first, always.
6. **Pre-agreed thresholds.** Gates were signed at Gate 14. Moving a
   threshold at Day 90 requires a written amendment explaining why the
   original threshold was wrong, not merely unmet.

## What each outcome says about the pilot

Expand means the operating system worked. Remediate means it found the
blocker cheaply. Narrow means it mapped the true envelope. Stop means it
prevented a larger, more expensive failure. All four are successful pilot
outcomes; the only failure mode is a Day 90 decision made without evidence.
