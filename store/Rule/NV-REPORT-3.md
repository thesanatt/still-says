---
type: Rule
category: reporting_requirement
engine_use: decision
name: NV-REPORT-3
p_alternatives: "[\"forensic_exam\"]"
p_required: false
pinpoint: Nevada State Plan for Services for Victims of Crime 300.12(C)(1)
summary: Program policy lets a claim be approved without a police report when a sexual assault survivor had a forensic exam, as long as there is enough documentation that a crime happened.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/forensic_exam]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/NV-S7]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/NV-EXAM-5]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/NV-REPORT-1]]"
---

when a sexual assault victim submits to a forensic examination but does not file a law enforcement report, the Compensation Officer may approve the claim without a crime report as long as there is sufficient documentation that a crime was committed against the applicant.
