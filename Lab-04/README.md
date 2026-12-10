# Lab 04 – Handling Alerts & Pop-ups

**Manual:** `SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf`
**Website tested:** https://demoqa.com/alerts

The lab covers switching to a JavaScript dialog with `driver.switch_to.alert`,
reading its text, `accept()` (OK), `dismiss()` (Cancel) and typing into a
prompt with `send_keys()`.

## Tasks

| Folder | Manual item | What it does | Result |
|---|---|---|---|
| `Exercises/Exercise-01` | Exercise 1 | Simple alert – read text, accept | "You clicked a button" |
| `Exercises/Exercise-02` | Exercise 2 | Confirm – dismiss, read page result | "You selected Cancel" |
| `Exercises/Exercise-03` | Exercise 3 | Prompt – type the manual's value, accept | "You entered Hassan Raza" |
| `Tasks/Task-01` | Lab Task 1 | Handle all three dialog types in one session | All three handled – PASS |
| `Tasks/Task-02` | Lab Task 2 | Dismiss a confirm and print the page result | "You selected Cancel" – PASS |
| `Tasks/Task-03` | Lab Task 3 | Enter my name in a prompt and verify it on the page | "You entered Abdul Hadi Qureshi" – PASS |

A JavaScript alert cannot be captured in a screenshot while it is open, so each
screenshot shows the page **after** the dialog was handled, with the result text visible.

## Output

* `Output/results/<task>-output.txt` – full console output with date, time and versions.
* `Output/screenshots/<task>-output.png` – browser screenshot of the result.
* `Output/screenshots/<task>-console.png` – image of the captured console output.
