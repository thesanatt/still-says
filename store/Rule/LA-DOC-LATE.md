---
type: Rule
category: required_document
engine_use: information
name: LA-DOC-LATE
p_document: other
p_note: A letter of explanation when filing late. The form still says one year, but Act 684 (effective Aug. 1, 2026) gives three years from the crime, so this matters only past the statutory period.
pinpoint: Application form page 1
summary: The form asks for a letter of explanation when filing after the deadline it prints.
IN_CATEGORY:
  - "[[Category/required_document]]"
QUOTES:
  - "[[Source/LA-S2]]"
REQUIRES:
  - "[[Document/other]]"
RESTATES:
  - agrees: false
    basis: reviewed
    field: filing period (years)
    high: "3"
    low: "1"
    target: "[[Rule/LA-DEADLINE-1]]"
---

If you are filing later than one year, you must attach a letter of explanation.
