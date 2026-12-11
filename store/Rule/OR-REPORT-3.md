---
type: Rule
category: reporting_requirement
engine_use: decision
name: OR-REPORT-3
p_alternatives: "[\"forensic_exam\", \"medical_provider\", \"protective_order\"]"
p_required: true
pinpoint: CVC brochure (2024), Reporting Requirements
summary: Survivors can meet the reporting requirement by reporting to police, telling a medical or mental health provider, getting a protective order, or getting a forensic exam.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/forensic_exam]]"
  - "[[ReportAlternative/medical_provider]]"
  - "[[ReportAlternative/protective_order]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/OR-S4]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/OR-REPORT-4]]"
---

You may report your crime in one of the following ways: • Report to law enforcement • Report to a medical or mental health provider • Obtain a protective order • Obtain a forensic medical exam due to sexual assault or strangulation
