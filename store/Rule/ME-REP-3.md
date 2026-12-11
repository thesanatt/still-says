---
type: Rule
category: reporting_requirement
engine_use: decision
fragment_url: https://www.maine.gov/ag/crime-victims/sexual-assault-forensic-examinations-safe#:~:text=If%20you%20need%20help%20with,Victims%27%20Compensation%20Program%20will%20apply.
name: ME-REP-3
p_alternatives: "[]"
p_required: true
pinpoint: Maine AG SAFE page, Notice to sexual assault victims
summary: The free forensic exam does not require a police report, but a regular compensation claim for other costs does.
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/ME-S3]]"
RESTATES:
  - agrees: false
    basis: derived
    field: required
    high: "False"
    low: "True"
    target: "[[Rule/ME-EXAM-3]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/ME-REP-1]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/ME-REP-2]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/ME-REP-4]]"
---

If you need help with these expenses, you may file a Victims' Compensation Application, but, in that case, you will need to report the crime to law enforcement and other requirements of the Victims' Compensation Program will apply.
