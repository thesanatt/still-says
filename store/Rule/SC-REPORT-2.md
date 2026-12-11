---
type: Rule
category: reporting_requirement
engine_use: decision
name: SC-REPORT-2
p_alternatives: "[\"forensic_exam\"]"
p_required: false
pinpoint: DCVC sexual assault brochure, Sexual Assault Program
summary: For sexual assault, the program says law enforcement is involved in processing a compensation application unless the victim files anonymously.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/forensic_exam]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/SC-S9]]"
RESTATES:
  - agrees: false
    basis: derived
    field: required
    high: "True"
    low: "False"
    target: "[[Rule/SC-REPORT-1]]"
  - agrees: false
    basis: derived
    field: required
    high: "True"
    low: "False"
    target: "[[Rule/SC-REPORT-4]]"
---

Please Note: Law enforcement will be involved as the crime victim compensation application is processed, unless the victim files anonymously.
