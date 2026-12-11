---
type: Rule
category: excluded_expense
engine_use: decision
fragment_url: https://lni.wa.gov/claims/crime-victim-claims/who-can-file-and-what-is-covered#:~:text=We%20don%27t%20pay%20for%20the,or%20damage%20of%20personal%20property
name: WA-EXC-CLEANUP
p_expense: crime_scene_cleanup
pinpoint: L&I Who Can File and What is Covered, How much we may pay
summary: The program does not pay for crime scene cleanup.
EXCLUDES:
  - "[[Expense/crime_scene_cleanup]]"
IN_CATEGORY:
  - "[[Category/excluded_expense]]"
QUOTES:
  - "[[Source/WA-S16]]"
---

We don't pay for the following Crime scene cleanup Identity theft Loss or damage of personal property
