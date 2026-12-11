---
type: Rule
category: reporting_requirement
engine_use: decision
fragment_url: https://www.michigan.gov/mdhhs/safety-injury-prev/publicsafety/crimevictims/crime-victim-compensation/do-i-qualify#:~:text=The%20crime%20must%20be%20reported,lieu%20of%20reporting%20to%20police.
name: MI-REPORT-3
p_alternatives: "[\"forensic_exam\"]"
p_required: true
pinpoint: MDHHS Do I Qualify?, Eligibility Requirements
summary: The program says a sexual assault forensic exam may be used in place of a police report.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/forensic_exam]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/MI-S10]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/MI-REPORT-1]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/MI-REPORT-2]]"
---

The crime must be reported to law enforcement (waivers may apply). If the crime was a sexual assault, then a sexual assault forensic exam may be used in lieu of reporting to police.
