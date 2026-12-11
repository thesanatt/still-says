---
type: Rule
category: required_document
engine_use: information
name: WY-DOC-5
p_document: insurance_statement
p_note: Copy of insurance card
pinpoint: Application, Insurance/Other Collateral Sources
summary: Attach a copy of the insurance card; bills go to insurance or other sources first.
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/WY-S5]]"
REQUIRES:
  - "[[Document/insurance_statement]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/WY-DOC-6]]"
---

All bills must be submitted to your insurance carrier or other sources before applying. Please attach copy of insurance card.
