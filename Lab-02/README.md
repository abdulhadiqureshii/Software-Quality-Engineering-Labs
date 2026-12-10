# Lab 02 – Defect Life Cycle, Bug Reporting, Severity & Priority

**Manual:** `STQA_Lab_Manual_02.pdf` (Software Testing & QA – Lab Manual 02, Hassan Raza)
**Application under test:** https://www.saucedemo.com/ (Swag Labs)
**Accounts:** `problem_user`, `performance_glitch_user`, `standard_user` (baseline) – public practice password `secret_sauce`

This is a manual-testing lab. To make every observation repeatable and backed by
evidence, the exploration steps were carried out with Selenium scripts on the live
site; each script records exactly what the page showed and saves a screenshot. The
classification, reports and triage are written from those recorded results.

## Tasks and deliverables

| Folder | Manual item | What is inside | Result |
|---|---|---|---|
| `Tasks/Task-01` | Task 1 – Environment & bug-hunting setup | Script: log in as problem_user, confirm Products page, screenshot of the image issue | standard_user 6 different images, problem_user 1 |
| `Tasks/Task-02` | Task 2 – Exploratory bug hunting | Script exploring Products, sorting, cart, details and checkout for both accounts + load-time comparison | **10 observations** → `task-02-observations.csv` |
| `Tasks/Task-03` | Task 3 – Classify each defect (Sections 8 worksheet) | `defect_classification.md` / `.csv` | 10 defects with severity, priority and one-line reasons |
| `Tasks/Task-04` | Task 4 – Formal defect reports (Section 9 worksheet) | `defect_reports.md` / `.csv` | 7 full reports (manual asks for 5) |
| `Exercises/Exercise-01` | Section 7 – Life cycle simulation | `life_cycle_simulation.md` + real retest script | Partner triage: 7 Open, 2 Duplicate; BUG_006 retest **Reopened**; 60% Major/Critical |
| `Exercises/Exercise-02` | Section 10 – Challenge: checkout flow | Script running 10 test conditions + `checkout_defects.md` | 7 PASS, 3 FAIL → 3 real defects |
| `Conclusion.md` | Deliverables – short conclusion | 6 sentences | – |

## Deliverables checklist (manual Section 12)

- [x] Environment / bug-hunting screenshots (Task 1) – `task-01-products-problem_user.png`
- [x] At least 8 raw observations across both accounts – 10 in `task-02-observations.csv`
- [x] At least 5 formal defect reports with severity and priority – 7 in Task 04
- [x] Peer-triage notes for at least 3 defects – 9 partner defects triaged in Exercise 01
- [x] At least 3 defects / test conditions from the Challenge Exercise – 10 conditions, 3 defects
- [x] Short conclusion (5–7 sentences) – `Conclusion.md`

## Output

* `Output/results/` – console output of every script (`<task>-output.txt`), `task-02-observations.csv`,
  `exercise-02-checkout-conditions.csv`.
* `Output/screenshots/` – evidence screenshots named after the observation or condition they prove,
  plus `<task>-console.png` images of the captured console output.

## Something found while testing

After two logins in the same browser session, SauceDemo silently ignores further
Login clicks (no error, the form just stays). The exploration scripts therefore open a
fresh browser session for each login.
