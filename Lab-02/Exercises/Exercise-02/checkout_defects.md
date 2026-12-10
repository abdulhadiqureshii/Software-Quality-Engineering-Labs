# Lab 02 – Exercise 02: Challenge Exercise – Checkout Flow

**Student:** Abdul Hadi Qureshi (CSC-23F-115)
**Source:** STQA_Lab_Manual_02.pdf – Section 10, pages 7-8
**Account:** standard_user · **Tested:** 10 Dec 2026, Chrome 158, Windows 11

> **REQ-CHECKOUT-01** A logged-in customer shall be able to complete checkout by
> providing shipping information and confirming an order summary that matches the
> items in their cart.

## Test conditions (10 executed – manual asks for at least 6)

All of these were executed on the live site by `exercise_02_checkout_challenge.py`;
full output is in `Output/results/exercise-02-output.txt` and
`Output/results/exercise-02-checkout-conditions.csv`.

| ID | Condition | Expected | Actual | Status |
|---|---|---|---|---|
| C1 | First Name left blank | Error naming First Name | "Error: First Name is required" | PASS |
| C2 | Last Name left blank | Error naming Last Name | "Error: Last Name is required" | PASS |
| C3 | Postal Code left blank | Error naming Postal Code | "Error: Postal Code is required" | PASS |
| C4 | Postal Code `ABC!@#$%` | Rejected – digits only | Accepted, moved to Checkout: Overview | **FAIL** |
| C5 | 300-character First and Last Name | A maximum length or a warning | All 300 characters accepted | **FAIL** |
| C6 | 3 items ($29.99, $9.99, $15.99) – check totals | Item total 55.97, Total = Item total + Tax | Item total 55.97, Tax 4.48 (8.00%), Total 60.45 | PASS |
| C7 | Browser Back from Overview to the form | Typed details still filled in | Form returned empty (all three fields blank) | **FAIL** |
| C8 | Refresh on Checkout: Overview | Same items still listed | 3 items before, 3 after | PASS |
| C9 | Finish with 3 items | Confirmation, cart emptied | "Thank you for your order!", badge gone | PASS |
| C10 | Finish with 1 item | Confirmation, cart emptied | "Thank you for your order!", badge gone | PASS |

## Defects found (manual asks for at least 3 – all three below are real)

### BUG_C01 – Postal Code accepts letters and symbols

| Field | Detail |
|---|---|
| Steps | 1. Log in as standard_user, add 1 item, Cart → Checkout. 2. First `Abdul`, Last `Qureshi`, Postal Code `ABC!@#$%`. 3. Continue. |
| Expected | The postal code is rejected with a message (it should contain digits only). |
| Actual | Accepted; Checkout: Overview opens. |
| Severity / Priority | Minor / Medium |
| Status | New |
| Attachment | `exercise-02-C4-postal-symbols.png` |

### BUG_C02 – No maximum length on First/Last Name

| Field | Detail |
|---|---|
| Steps | Same as above with 300 × "A" in First Name and in Last Name, Postal Code `75500`. |
| Expected | A sensible maximum length is enforced, or the user is warned. |
| Actual | All 300 characters accepted; Checkout: Overview opens. |
| Severity / Priority | Trivial / Low |
| Status | New |
| Attachment | `exercise-02-C5-long-names.png` |

### BUG_C03 – Browser Back clears the shipping information

| Field | Detail |
|---|---|
| Steps | 1. Fill the checkout form and press Continue. 2. On Checkout: Overview press the browser Back button. |
| Expected | Checkout: Your Information shows the details that were typed. |
| Actual | The form is empty – First Name, Last Name and Postal Code are all blank. |
| Severity / Priority | Minor / Low |
| Status | New |
| Attachment | `exercise-02-C7-back-button.png` |
