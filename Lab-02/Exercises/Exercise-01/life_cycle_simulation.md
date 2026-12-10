# Lab 02 – Exercise 01: Defect Logging and Life Cycle Simulation

**Student:** Abdul Hadi Qureshi (CSC-23F-115)
**Source:** STQA_Lab_Manual_02.pdf – Section 7, page 7

## Step 1 – Exchange defect logs with a partner

* **My log given to the partner:** `Tasks/Task-04/defect_reports.csv` (7 reports, BUG_001–BUG_007).
* **Partner's log I received:** a classmate's Lab 02 defect report file with 9 reports
  (written here as P-BUG_001 … P-BUG_009 so they are not confused with mine).
* **Partner:** ______________________ (name / reg. no.)

## Step 2 – Triage of the partner's defects

For each partner defect I decided whether it should move to **Open**, **Rejected**
or **Duplicate**. Before deciding, I checked each one against what I saw on the live
site myself on 10 Dec 2026 (my Task 02 run at 22:27, evidence in `Output/`).

| Partner bug | Partner's title (short) | Partner Sev/Pri | My decision | One-sentence justification |
|---|---|---|---|---|
| P-BUG_001 | performance_glitch_user login delay (~5.1 s) | Minor / Medium | **Open** | I reproduced it on the live site (5.15 s and 5.64 s vs 0.19 s / 0.16 s), so it is a valid defect. |
| P-BUG_002 | All product images show the same picture | Major / Medium | **Open** | Reproduced: all six products use `sl-404-Cq1a9k9X.jpg` under problem_user. |
| P-BUG_003 | Name (Z to A) sorting leaves list unchanged | Minor / Medium | **Open** | Reproduced; I keep this one as the main sorting report. |
| P-BUG_004 | Price (low to high) sorting unchanged | Minor / Medium | **Duplicate** of P-BUG_003 | Same root cause – the partner's own evidence shows the sort control stays on "az" for every option, so one fix covers all three. |
| P-BUG_005 | Price (high to low) sorting unchanged | Minor / Medium | **Duplicate** of P-BUG_003 | Same root cause as P-BUG_004. |
| P-BUG_006 | Bolt T-Shirt Add to cart does nothing | Major / High | **Open** | Valid, but too narrow – on the live site 4 of 6 products fail (Bolt T-Shirt, Fleece Jacket, Onesie, Test.allTheThings() T-Shirt), so the title should be widened. |
| P-BUG_007 | Backpack Remove does not remove the item | Major / High | **Open** | Reproduced: badge stayed the same after Remove. |
| P-BUG_008 | Backpack title opens Fleece Jacket details | Major / High | **Open** | Reproduced exactly (Backpack → Fleece Jacket, $49.99). |
| P-BUG_009 | Last Name overwrites First Name, blocks checkout | Major / High | **Open** | Reproduced; I would raise severity to Critical because no order can be placed at all. |

**Result:** 7 Open, 2 Duplicate, 0 Rejected. No partner defect was "works as designed".

**Where we disagreed:** the partner rated the sorting bugs *Minor* (I said *Major*,
because the whole feature does nothing) and the checkout bug *Major* (I said
*Critical*, because it blocks every purchase). These are exactly the kind of
severity differences triage meetings are for.

## Step 3 – One full life cycle: BUG_006 (Last Name cannot be entered at checkout)

| # | Status | Who | Note |
|---|---|---|---|
| 1 | **New** | Tester (me) | Logged on 10 Dec 2026 with steps, expected/actual and screenshots. |
| 2 | **Assigned** | QA lead | Assigned to the front-end developer of the checkout form. |
| 3 | **Open** | Developer | Accepted as valid – reproducible every time. |
| 4 | **Fixed** | Developer | *Simulated developer comment:* "The Last Name input was writing its value into the First Name state. Bound `last-name` to its own state field and added a unit test for all three inputs. Ready for retest." |
| 5 | **Retest** | Tester (me) | Re-executed the exact report steps on the live site: `exercise_01_retest_bug_006.py`, run 10 Dec 2026 22:33. |
| 6 | **Reopened** | Tester (me) | Retest FAILED – fields after typing were First Name `i`, Last Name empty, Postal Code `75500`; Continue showed "Error: Last Name is required". Same behaviour as reported, so the bug goes back to Open. |

The developer comment in row 4 is part of the simulation (the public demo site is not
really fixed by anyone). The retest in rows 5–6 is real – its console output is in
`Output/results/exercise-01-output.txt` and its screenshots are
`exercise-01-retest-bug-006-form.png` and `exercise-01-retest-bug-006-continue.png`.

## Step 4 – Calculations

| Item | Value |
|---|---|
| Total defects logged today | **10** (7 formal reports in Task 04 + 3 from the Challenge Exercise) |
| Critical | 2 (DEF_03, DEF_06) |
| Major | 4 (DEF_01, DEF_02, DEF_04, DEF_05) |
| Major or Critical | 6 |
| **Percentage Major or Critical** | 6 ÷ 10 × 100 = **60%** |
