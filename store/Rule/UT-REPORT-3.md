---
type: Rule
category: reporting_requirement
engine_use: decision
fragment_url: https://crimevictim.utah.gov/help-for-victims/victim-compensation/apply-for-compensation/#:~:text=In%20cases%20of%20sexual%20assault%2C,place%20of%20a%20police%20report.
name: UT-REPORT-3
p_alternatives: "[\"advocate\"]"
p_required: false
pinpoint: UOVC Apply for Compensation page, Eligibility
summary: The program says that in sexual assault cases a sexual assault victim service provider can complete a questionnaire in place of a police report.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/advocate]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/UT-S3]]"
RESTATES:
  - agrees: false
    basis: derived
    field: required
    high: "True"
    low: "False"
    target: "[[Rule/UT-REPORT-1]]"
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/UT-REPORT-2]]"
---

In cases of sexual assault, a questionnaire can be completed by a sexual assault victim service provider in place of a police report.
