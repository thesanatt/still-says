---
type: Rule
category: reporting_requirement
engine_use: decision
name: SD-REPORT-2
p_alternatives: "[]"
p_required: true
p_within_days: 5
pinpoint: Primary Application, Eligibility
summary: If the crime was not reported within 5 days of when it happened, or the victim did not cooperate, the application asks for a letter explaining the late report or the decision not to cooperate.
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/SD-S6]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/SD-REPORT-1]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/SD-REPORT-3]]"
---

If the crime was not reported within 5 days of the date that it occurred or if the victim did not cooperate, please submit a letter explaining the reason for the delay in reporting or decision not to cooperate.
