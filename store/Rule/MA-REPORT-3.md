---
type: Rule
category: reporting_requirement
engine_use: decision
name: MA-REPORT-3
p_alternatives: "[\"protective_order\", \"other\"]"
p_required: true
pinpoint: 124 CMR 2.05(4)(c)
summary: Applying to a court for a restraining or harassment prevention order with a supporting affidavit, or applying for a criminal complaint, counts as a report to law enforcement.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/other]]"
  - "[[ReportAlternative/protective_order]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/MA-S11]]"
RESTATES:
  - agrees: true
    basis: derived
    field: ""
    high: ""
    low: ""
    target: "[[Rule/MA-REPORT-1]]"
---

The reporting of a crime to a court through a citizen application for a restraining order under M.G.L. c. 209A, and M.G.L. c. 258E, accompanied by an affidavit in support of the application for protection, or through a citizen application for a criminal complaint, shall constitute a report to law enforcement authorities.
