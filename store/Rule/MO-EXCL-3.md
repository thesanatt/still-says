---
type: Rule
category: excluded_expense
engine_use: information
name: MO-EXCL-3
p_expense: other
p_item: rent, mortgage, utilities
pinpoint: CVC Brochure (Rev. 1/2024), What CVC Cannot Pay
summary: Rent, mortgage, and utilities are not paid.
EXCLUDES:
  - "[[Expense/other]]"
IN_CATEGORY:
  - "[[Category/excluded_expense]]"
QUOTES:
  - "[[Source/MO-S3]]"
---

Rent/Mortgage/Utilities
