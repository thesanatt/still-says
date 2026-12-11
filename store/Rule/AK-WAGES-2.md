---
type: Rule
category: excluded_expense
engine_use: information
name: AK-WAGES-2
p_item: work time already covered by paid leave
pinpoint: "VCCB Application, Section 7: Lost Wage Information"
summary: Lost wage payments cover only leave without pay, not days already covered by paid leave.
EXCLUDES:
  - "[[Expense/lost_wages]]"
IN_CATEGORY:
  - "[[Category/excluded_expense]]"
QUOTES:
  - "[[Source/AK-S8]]"
---

Compensation is limited to leave without pay.
