---
type: Rule
category: required_document
engine_use: information
name: MO-DOC-WAGES-SELF
p_document: wage_verification
p_note: |-
  For lost wages when self-employed: signed federal income tax returns for the year of the crime and the year before.
pinpoint: Form 812-1321 (10-18), Section VIII
summary: If self-employed, include signed federal tax returns for the year of the crime and the year before.
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/MO-S6]]"
REQUIRES:
  - "[[Document/wage_verification]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/MO-DOC-WAGES]]"
---

If victim was self-employed, submit copies of signed Federal Income Tax returns from the year of the crime and the year preceding the crime.
