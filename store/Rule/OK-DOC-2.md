---
type: Rule
category: required_document
engine_use: information
name: OK-DOC-2
p_document: itemized_bill
p_note: All itemized medical statements for the injuries listed in Section I.
pinpoint: Official Claim Form (Revised June 2019), Instructions, Section I
summary: List the injuries from the crime and attach all itemized medical statements.
ABOUT:
  - "[[Expense/medical]]"
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/OK-S12]]"
REQUIRES:
  - "[[Document/itemized_bill]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/OK-DOC-3]]"
---

List the injuries suffered as a result of the crime and attach all itemized medical statements.
