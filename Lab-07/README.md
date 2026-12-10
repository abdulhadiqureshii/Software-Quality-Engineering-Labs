# Lab 07 – Form Validation using Selenium

**Manual:** `SQE_Lab_07_Form_Validation_Hassan_Raza.pdf`
**Websites tested:** https://demoqa.com/automation-practice-form and
https://practice.expandtesting.com/register

The lab checks that forms reject bad input – not only by whether they submit,
but by reading each field's validity state, the browser's validation message
and the field's colour.

## Tasks

The manual numbers its final tasks **19, 20 and 21**; here they are Task-01, Task-02 and Task-03.

| Folder | Manual item | What it does | Result |
|---|---|---|---|
| `Exercises/Exercise-01` | Exercise 1 | Submit empty form, read First Name border colour | `rgb(220, 53, 69)` (red) |
| `Exercises/Exercise-02` | Exercise 2 | Four invalid emails + one valid, read `validationMessage` | Invalid: "Please match the requested format." Valid: no message |
| `Tasks/Task-01` | Task 19 | All required fields empty → check every field's error | All 6 required inputs flagged, form not submitted – PASS |
| `Tasks/Task-02` | Task 20 | Phone field must not accept letters | Letters can be typed, but the field is invalid and the form will not submit; 10 digits are accepted – PASS |
| `Tasks/Task-03` | Task 21 | Mismatched password and confirm password | "Passwords do not match." and no registration – PASS |

### Why Task 21 uses a different website

The DemoQA practice form has no password or confirm-password field, so the
password-confirmation task uses the public automation-practice register page at
practice.expandtesting.com, which has Username, Password and Confirm Password.
Only mismatched passwords are submitted, so no account is created.

### Note on Task 20

The phone box lets letters be *typed* (its rules are `pattern="\d*"`,
`maxlength=10`), but the browser marks the field invalid and blocks
submission. The script records both facts, and a 10-digit number is used as a
positive control to prove the rejection was caused by the letters.

## Output

* `Output/results/<task>-output.txt` – full console output with date, time and versions.
* `Output/screenshots/` – browser screenshots from each script, plus `<task>-console.png`.
