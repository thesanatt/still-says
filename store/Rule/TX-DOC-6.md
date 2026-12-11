---
type: Rule
category: required_document
engine_use: information
name: TX-DOC-6
p_document: insurance_statement
p_note: Health insurance card (the medical care page asks for one showing coverage dates).
pinpoint: CVC Application (rev. 10/15), instructions, page 1
summary: Send a copy of the health insurance card with the application.
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/TX-S16]]"
REQUIRES:
  - "[[Document/insurance_statement]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/TX-DOC-5]]"
---

If you have a copy of the police report, protective order with affidavit, hospital or doctor bills, health insurance card, or auto insurance declaration page (if the crime is auto-related), be sure to send them with the application.
