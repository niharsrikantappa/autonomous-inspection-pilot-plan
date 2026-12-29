#!/usr/bin/env python3
from pathlib import Path
import textwrap
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.patches import FancyBboxPatch

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'90_Day_Autonomous_Inspection_Pilot_Plan.pdf'
NAVY='#17365D'; TEAL='#0F766E'; GRAY='#475569'; LIGHT='#EEF4F7'

pages=[
('90-Day Autonomous Inspection Pilot Plan','Nihar Srikantappa | Technical Program Management portfolio project',[
('Core question','Can autonomous inspection create repeatable customer value at an intervention rate, safety profile, and operating cost that justify expansion?'),
('Scope note','Hypothetical planning artifact based on public autonomous-inspection concepts and enterprise AI deployment experience. Not a FieldAI document and not based on confidential customer information.'),
('Pilot scope','One site, one inspection zone, five to ten recurring checkpoints or routes, supervised operation first, limited unattended operation only after evidence-based gate approval.'),
('Success definition','Expansion is earned through mission completion, checkpoint completion, interventions per mission, safety behavior, data quality, customer adoption, support readiness, and unit economics. A successful demo alone is not enough.'),
]),
('Stage Gates','Each phase must earn the next operating envelope',[
('Days 1-14: Discovery and readiness','Confirm sponsor, site lead, safety lead, operator, IT/security, and data owner. Survey routes, hazards, narrow passages, connectivity, charging, exclusion zones, and baseline manual process. Agree mission, intervention, partial-completion, retry, escalation, and abort definitions.'),
('Day 14 gate','Ready for supervised pilot only if safety review, routes, data access, baseline metrics, acceptance criteria, and incident rehearsal are complete.'),
('Days 15-30: Supervised deployment','Configure missions, run acceptance tests, operate in lower-risk windows, log every intervention by cause, separate perception/localization/planning/environment/connectivity/process failures, and train customer operators.'),
('Day 30 gate','Routine supervised operation requires strong checkpoint completion, zero safety-critical incidents, categorized interventions, no unresolved severity-one defects, trained operators, and timely inspection delivery.'),
('Days 31-60: Routine operations','Expand windows and coverage only where data supports it. Trend intervention rate, near misses, recovery success, availability, data latency, findings acted on, operator minutes, and cost per completed inspection.'),
('Day 60 gate','Limited unattended operation requires sustained completion, intervention rate below the agreed ceiling, proven recovery behavior, staffed remote escalation, and written customer approval of the operating envelope.'),
]),
('Measurement and Escalation','The pilot is governed by evidence, not schedule pressure',[
('Primary KPIs','Mission success, checkpoint completion, interventions per mission and per operating hour, recovery success, safety incidents, near misses, robot availability, mean time to restore, inspection delivery latency, findings acted on, active users, operator minutes, and cost per completed inspection.'),
('Intervention taxonomy','Log trigger, location, checkpoint, responder, restoration minutes, mission impact, root-cause owner, corrective action, and repeat-cause status. Separate perception, localization, planning, environment change, connectivity, hardware, customer process, and operator error.'),
('Acceptance tests','Normal route, blocked corridor, moving obstacle, poor localization, unreachable checkpoint, connectivity loss, low battery, emergency stop, changed layout, and data delivery failure.'),
('Escalation','SEV 1 safety or security events stop operation and require formal review before restart. SEV 2 events require same-day TPM attention. SEV 3 events enter weekly corrective-action review. SEV 4 items are backlogged with owners and dates.'),
('Weekly operating review','Safety, mission outcomes, intervention causes, data value, adoption, reliability, changes, gate readiness, decisions needed, and next-week owners. One-page customer report with dashboard detail behind it.'),
]),
('Day 90 Decision','Expand, remediate, narrow, or stop',[
('Expand','Safety, intervention rate, customer value, adoption, support readiness, and unit economics meet agreed thresholds.'),
('Extend and remediate','Customer value is clear but one measurable blocker remains, such as repeat localization failure or support response gap.'),
('Narrow scope','The robot works in part of the site or during certain windows but not across the full proposed envelope.'),
('Stop','Safety cannot be assured, intervention economics do not work, the customer does not use the output, or the site cannot support the operating model.'),
('What this demonstrates','Customer discovery, cross-functional program planning, safety gating, acceptance testing, failure taxonomy, intervention economics, stakeholder communication, escalation design, rollback planning, and honest expansion decisions.'),
('Companion artifacts','Full plan, site survey checklist, weekly operating review template, incident report template, KPI definitions, risk register, and acceptance test matrix are included in the project package.'),
])]

with PdfPages(OUT) as pdf:
    for title,subtitle,sections in pages:
        fig=plt.figure(figsize=(8.5,11),dpi=200); fig.patch.set_facecolor('white')
        ax=fig.add_axes([0,0,1,1]); ax.set_xlim(0,850); ax.set_ylim(0,1100); ax.axis('off')
        ax.add_patch(FancyBboxPatch((0,1000),850,100,boxstyle='square,pad=0',facecolor=NAVY,edgecolor=NAVY))
        ax.text(48,1058,title,fontsize=21,weight='bold',color='white',va='center')
        ax.text(48,1024,subtitle,fontsize=10.5,color='#D7E6F2',va='center')
        y=955
        for heading,body in sections:
            wrapped=textwrap.wrap(body,96)
            height=58+len(wrapped)*17
            ax.add_patch(FancyBboxPatch((48,y-height),754,height,boxstyle='round,pad=8,rounding_size=10',facecolor=LIGHT,edgecolor='#D7E3EA'))
            ax.text(72,y-24,heading,fontsize=12.5,weight='bold',color=NAVY,va='center')
            ax.text(72,y-50,'\n'.join(wrapped),fontsize=10.2,color='#1F2937',va='top',linespacing=1.35)
            y-=height+24
        ax.text(48,34,'December 2026',fontsize=8.5,color=GRAY)
        pdf.savefig(fig,bbox_inches='tight',pad_inches=0); plt.close(fig)
print(OUT)
