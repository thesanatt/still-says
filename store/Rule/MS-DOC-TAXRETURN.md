---
type: Rule
category: required_document
engine_use: information
name: MS-DOC-TAXRETURN
p_document: wage_verification
p_note: Latest federal income tax return, only if self-employed and claiming lost wages.
pinpoint: Application (rev. 12.9.2025), Section D
summary: A self-employed applicant claiming lost wages attaches a copy of their latest federal income tax return.
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/MS-S4]]"
REQUIRES:
  - "[[Document/wage_verification]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/MS-DOC-WAGES]]"
---

If you are self-employed, attach a copy of your latest federal income tax return.
