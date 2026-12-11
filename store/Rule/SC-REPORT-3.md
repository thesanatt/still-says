---
type: Rule
category: reporting_requirement
engine_use: decision
name: SC-REPORT-3
p_alternatives: "[\"forensic_exam\"]"
p_required: false
pinpoint: |-
  DCVC Sexual Assault Program provider instructions, Anonymous Reporting: Sexual Assault (Acute) Protocols (Victims 18 and older), Anonymous Waiver Reporting Criteria
summary: The program's provider guide lists what the anonymous route needs. An eligible sexual assault claim is on file with the program. The crime happened in South Carolina. The hospital recorded the victim's physical or psychological injuries. The program got a compensation application with "Anonymous" written in section 4 within 180 days of the forensic exam.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/forensic_exam]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/SC-S12]]"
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

Anonymous Waiver Reporting Criteria: • An eligible Sexual Assault claim is on file with DCVC. • The crime must have occurred in SC. • The victim sustained physical or psychological injuries recorded by the hospital. • DCVC received a Compensation Application with “Anonymous” written in section 4, within 180 days from the date of forensic medical examination.
