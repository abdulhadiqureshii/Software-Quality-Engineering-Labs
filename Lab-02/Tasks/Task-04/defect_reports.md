# Lab 02 – Task 04: Formal Defect Reports

**Student:** Abdul Hadi Qureshi (CSC-23F-115)
**Source:** STQA_Lab_Manual_02.pdf – Section 6, Task 4 and Section 9 worksheet
**Environment for every report:** https://www.saucedemo.com/ · Google Chrome 158.0.8127.108 · Windows 11 · tested 10 Dec 2026
**Password for all accounts:** `secret_sauce` (public practice password from the manual)

All "Actual" results were observed on the live site and are backed by the
screenshot named in *Attachment* (folder `Lab-02/Output/screenshots/`).
The same reports are in `defect_reports.csv` for Excel.

---

### BUG_001 – Product images do not match product names (problem_user)

| Field | Detail |
|---|---|
| Module | Products (inventory) page |
| Preconditions | Logged out; on https://www.saucedemo.com/ |
| Steps to reproduce | 1. Log in as `problem_user`. 2. Look at the Products page. 3. Compare each product's image with its name (and with the same page under `standard_user`). |
| Expected result | Each product shows its own image (standard_user shows 6 different image files for 6 products). |
| Actual result | All 6 products show the same image file `sl-404-Cq1a9k9X.jpg`. |
| Severity / Priority | Major / Medium |
| Status | New |
| Attachment | `task-01-products-problem_user.png`, `task-01-products-standard_user.png` |

### BUG_002 – Product sorting has no effect (problem_user)

| Field | Detail |
|---|---|
| Module | Products page – sort dropdown |
| Preconditions | Logged in as `problem_user`, on the Products page |
| Steps to reproduce | 1. Open the sort dropdown. 2. Choose "Name (Z to A)". 3. Repeat with "Price (low to high)" and "Price (high to low)". |
| Expected result | The list is re-ordered (Z to A starts with "Test.allTheThings() T-Shirt (Red)"; low to high starts with $7.99 – as under standard_user). |
| Actual result | The order does not change for any option; it still starts "Sauce Labs Backpack, Sauce Labs Bike Light …" and prices "29.99, 9.99, 15.99 …". |
| Severity / Priority | Major / Medium |
| Status | New |
| Attachment | `task-02-sort-problem_user-name-za.png`, `task-02-sort-problem_user-price-low.png`, `task-02-sort-problem_user-price-high.png` |

### BUG_003 – "Add to cart" does nothing for 4 of 6 products (problem_user)

| Field | Detail |
|---|---|
| Module | Products page – Add to cart / cart badge |
| Preconditions | Logged in as `problem_user`, cart empty |
| Steps to reproduce | 1. Click "Add to cart" on each of the 6 products from top to bottom. 2. Watch the button text and the cart badge after each click. |
| Expected result | Every click changes the button to "Remove" and raises the badge by 1 (final badge 6, as under standard_user). |
| Actual result | Only Sauce Labs Backpack and Sauce Labs Bike Light are added. For Bolt T-Shirt, Fleece Jacket, Onesie and Test.allTheThings() T-Shirt (Red) the button stays "Add to cart" and the badge stays at 2. |
| Severity / Priority | Critical / High |
| Status | New |
| Attachment | `task-02-add-to-cart-problem_user.png`; per-product results for both accounts in `results/task-02-output.txt` |

### BUG_004 – "Remove" on the Products page does not update the cart (problem_user)

| Field | Detail |
|---|---|
| Module | Products page – Remove / cart badge |
| Preconditions | Logged in as `problem_user`, 2 items in the cart (badge shows 2) |
| Steps to reproduce | 1. Click "Remove" on Sauce Labs Backpack. 2. Look at the cart badge. |
| Expected result | The badge goes down to 1 and the button returns to "Add to cart". |
| Actual result | The badge stays at 2. |
| Severity / Priority | Major / High |
| Status | New |
| Attachment | `task-02-remove-problem-user.png` |

### BUG_005 – Product link opens the wrong product (problem_user)

| Field | Detail |
|---|---|
| Module | Products page → Product details page |
| Preconditions | Logged in as `problem_user`, on the Products page |
| Steps to reproduce | 1. Click the product name "Sauce Labs Backpack". |
| Expected result | The details page of Sauce Labs Backpack opens. |
| Actual result | The details page of "Sauce Labs Fleece Jacket" ($49.99) opens, and no product image is shown. |
| Severity / Priority | Major / High |
| Status | New |
| Attachment | `task-02-details-problem_user.png` |

### BUG_006 – Last Name cannot be entered at checkout, checkout blocked (problem_user)

| Field | Detail |
|---|---|
| Module | Checkout: Your Information |
| Preconditions | Logged in as `problem_user`, 1 item in the cart, on Checkout: Your Information |
| Steps to reproduce | 1. Type `Abdul` in First Name. 2. Type `Qureshi` in Last Name. 3. Type `75500` in Zip/Postal Code. 4. Click Continue. |
| Expected result | The three fields keep the typed values and the user moves to Checkout: Overview. |
| Actual result | After typing, First Name shows `i`, Last Name is empty and Postal Code is `75500`. Continue shows "Error: Last Name is required" and the order cannot proceed. |
| Severity / Priority | Critical / High |
| Status | New |
| Attachment | `task-02-checkout-form-problem_user.png`, `task-02-checkout-continue-problem_user.png` |

### BUG_007 – Products page loads about 30× slower (performance_glitch_user)

| Field | Detail |
|---|---|
| Module | Login → Products page |
| Preconditions | Logged out; on https://www.saucedemo.com/ |
| Steps to reproduce | 1. Log in as `performance_glitch_user`. 2. Measure the time from clicking Login until the product list is visible. 3. Repeat with `standard_user`. (2 runs each.) |
| Expected result | The Products page appears in about the same time as for standard_user (0.19 s and 0.16 s measured). |
| Actual result | 5.15 s and 5.64 s – average 5.40 s, about 30.7× slower. |
| Severity / Priority | Minor / Medium |
| Status | New |
| Attachment | `task-02-performance-glitch-products.png`; timings in `results/task-02-output.txt` |

---

**Total formal reports:** 7 (the manual asks for at least 5). The three
Challenge Exercise defects are reported separately in
`Exercises/Exercise-02/checkout_defects.md`.
