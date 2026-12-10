# Lab 02 – Task 03: Classify Each Defect

**Student:** Abdul Hadi Qureshi (CSC-23F-115) · **AUT:** https://www.saucedemo.com/ · **Tested on:** 10 Dec 2026, Chrome 158, Windows 11
**Source:** STQA_Lab_Manual_02.pdf – Section 6, Task 3

Every defect below comes from an observation recorded in Task 02
(`Output/results/task-02-observations.csv`, evidence in `Output/screenshots/`).
Severity = technical impact (decided by me as the tester).
Priority = how soon the business needs it fixed.

Scale used — **Severity:** Critical / Major / Minor / Trivial · **Priority:** High / Medium / Low

## Defect identification worksheet (manual Section 8)

| ID | Observation / condition (from Task 02) | Account | Suspected severity | Suspected priority |
|---|---|---|---|---|
| DEF_01 | All 6 products show the same image file `sl-404-Cq1a9k9X.jpg` (OBS_02) | problem_user | Major | Medium |
| DEF_02 | Sorting by Name (Z to A), Price (low to high) and Price (high to low) leaves the list unsorted (OBS_03–05) | problem_user | Major | Medium |
| DEF_03 | "Add to cart" works for only 2 of 6 products; Bolt T-Shirt, Fleece Jacket, Onesie and Test.allTheThings() T-Shirt (Red) never reach the cart (OBS_06) | problem_user | Critical | High |
| DEF_04 | Clicking "Remove" on the Products page does not lower the cart badge (stays 2) (OBS_07) | problem_user | Major | High |
| DEF_05 | Clicking "Sauce Labs Backpack" opens the page of "Sauce Labs Fleece Jacket" (OBS_08) | problem_user | Major | High |
| DEF_06 | On Checkout: Your Information, typing the Last Name changes the First Name instead; Last Name stays empty, so checkout stops with "Error: Last Name is required" (OBS_09–10) | problem_user | Critical | High |
| DEF_07 | Products page takes 5.40 s on average after Login, against 0.18 s for standard_user – about 30× slower (OBS_01) | performance_glitch_user | Minor | Medium |
| DEF_08 | Postal Code accepts `ABC!@#$%` (letters and symbols) – Challenge C4 | standard_user | Minor | Medium |
| DEF_09 | First/Last Name accept 300 characters with no limit or warning – Challenge C5 | standard_user | Trivial | Low |
| DEF_10 | Browser Back from Checkout: Overview returns to an empty form; all typed details are lost – Challenge C7 | standard_user | Minor | Low |

## Classification with one-sentence justification

| ID | Severity | Why (technical impact) | Priority | Why (business urgency) |
|---|---|---|---|---|
| DEF_01 | Major | The product images are wrong data, so the customer cannot see what each product looks like. | Medium | Customers can still read the name and price, but it looks broken and hurts trust. |
| DEF_02 | Major | A whole feature (sorting) does nothing for every option. | Medium | With only 6 products a customer can still find items without sorting. |
| DEF_03 | Critical | Four of six products can never be bought – the core purchase function fails. | High | Every failed add-to-cart is a lost sale. |
| DEF_04 | Major | The cart state shown to the user is wrong after a Remove. | High | The customer may pay for an item they removed, leading to refunds and complaints. |
| DEF_05 | Major | The link sends the user to the wrong product's data. | High | A customer can end up buying the wrong product. |
| DEF_06 | Critical | No order can be completed because a required field cannot be filled. | High | It blocks 100% of checkouts for this account – no revenue at all. |
| DEF_07 | Minor | Functionally everything works; only the response is slow. | Medium | A 5-second wait on every login is a bad first impression and may make users leave. |
| DEF_08 | Minor | Invalid postal codes are stored, but the order still completes. | Medium | Wrong shipping data can cause failed deliveries. |
| DEF_09 | Trivial | No crash or data loss; only very long text is accepted. | Low | Real users rarely type 300-character names. |
| DEF_10 | Minor | Typed data is lost on a common navigation action. | Low | Annoying, but the user can type the details again. |

## Totals

* Defects identified: **10** (7 in Task 02 across problem_user and performance_glitch_user, 3 from the Challenge Exercise)
* Critical: 2 · Major: 4 · Minor: 3 · Trivial: 1
* Major or Critical: **6 of 10 = 60%**
* Combination worth noting: **DEF_07 is Minor severity but Medium priority** – the system works, yet the business still cares because slowness is visible to every user.
