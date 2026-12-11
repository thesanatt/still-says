---
type: Rule
category: reporting_requirement
engine_use: decision
name: GA-REPORT-3
p_alternatives: "[\"medical_provider\", \"other\"]"
p_required: true
pinpoint: Application and Instructions, Please Note
summary: The application says the incident must be reported to law enforcement or an investigative agency, which can include medical authorities, DFCS, APS, the courts or the school system; an arrest or prosecution is not required.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/medical_provider]]"
  - "[[ReportAlternative/other]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/GA-S10]]"
RESTATES:
  - agrees: false
    basis: reviewed
    field: report to authorities
    high: no police report needed for sexual assault after May 12 2008
    low: must be reported
    target: "[[Rule/GA-REPORT-2]]"
---

While the incident must be reported to law enforcement or an investigative agency (DFCS, APS, the courts, medical authorities, or the school system), arrest and/or prosecution of an offender is not a program or eligibility requirement.
