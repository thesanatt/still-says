---
type: Rule
category: reporting_requirement
engine_use: decision
fragment_url: https://cjcc.georgia.gov/victims-compensation/frequently-asked-questions#:~:text=If%20the%20sexual%20assault%20occurred,that%20a%20sexual%20assault%20occurred.
name: GA-REPORT-2
p_alternatives: "[\"forensic_exam\"]"
p_required: false
pinpoint: CJCC Victims Compensation FAQ
summary: For sexual assaults after May 12, 2008, the program says no police report is required; it may use documentation from the forensic medical exam instead.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/forensic_exam]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/GA-S3]]"
RESTATES:
  - agrees: false
    basis: reviewed
    field: police report
    high: report within 72 hours unless good cause
    low: not required (sexual assault)
    target: "[[Rule/GA-REPORT-1]]"
---

If the sexual assault occurred after May 12, 2008 you are not required to have a police report to apply for the CVCP. The program may use documentation from the forensic medical exam which shows that a sexual assault occurred.
