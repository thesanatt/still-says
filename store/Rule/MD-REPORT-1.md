---
type: Rule
category: reporting_requirement
engine_use: decision
fragment_url: https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gcp&section=11-810&enactments=false#:~:text=The%20Board%20shall%20accept%20as,evidence%20the%20Board%20considers%20probative.
name: MD-REPORT-1
p_alternatives: "[\"medical_provider\", \"advocate\", \"protective_order\", \"other\"]"
p_required: false
pinpoint: Md. Code, Crim. Proc. 11-810(b)
summary: A police report is one kind of evidence the Board must accept. It is not the only one. The Board must also accept medical records showing an injury that fits the crime. It must accept a sworn statement from a qualified third party, and a peace order or protective order. It must also accept any other evidence it thinks helps prove what happened.
ACCEPTS_INSTEAD:
  - "[[ReportAlternative/advocate]]"
  - "[[ReportAlternative/medical_provider]]"
  - "[[ReportAlternative/other]]"
  - "[[ReportAlternative/protective_order]]"
IN_CATEGORY:
  - "[[Category/reporting_requirement]]"
QUOTES:
  - "[[Source/MD-S4]]"
---

The Board shall accept as evidence: (1) a report produced by a law enforcement agency; (2) medical records documenting an injury consistent with the alleged crime; (3) a sworn statement from a qualified third party; (4) a peace order issued under Title 3, Subtitle 15 of the Courts Article; (5) a protective order issued under Title 4, Subtitle 5 of the Family Law Article; and (6) any other evidence the Board considers probative.
