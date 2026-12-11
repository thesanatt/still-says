---
type: Rule
category: required_document
engine_use: information
name: KY-DOC-7
p_document: wage_verification
p_note: self-employed claimants send tax returns
pinpoint: CVCB Documents to include, item 4(a)
summary: A self-employed claimant seeking lost earnings sends the preceding two years of tax returns.
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/KY-S22]]"
REQUIRES:
  - "[[Document/wage_verification]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/KY-DOC-6]]"
---

If you are selfemployed, please submit the preceding two years' worth of tax returns.
