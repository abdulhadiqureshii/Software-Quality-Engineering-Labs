# Lab 05 – Waiting Mechanisms (Basic)

**Manual:** `SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf`
**Website tested:** https://demoqa.com/dynamic-properties

The page has three buttons that change about 5 seconds after it loads, which
makes it a good place to see why tests need waits. The lab covers the global
implicit wait (`driver.implicitly_wait`) and explicit waits with
`WebDriverWait` + `expected_conditions`.

## Tasks

| Folder | Manual item | What it does | Result |
|---|---|---|---|
| `Exercises/Exercise-01` | Exercise 1 | Implicit wait, find `enableAfter` | Found – but still disabled when found |
| `Exercises/Exercise-02` | Exercise 2 | Explicit wait for clickable `enableAfter`, then visible `colorChange` | Clicked after it became clickable |
| `Tasks/Task-01` | Lab Task 1 | Explicit wait for each dynamic button, then click it | All three clicked at about 5 s – PASS |
| `Tasks/Task-02` | Lab Task 2 | Time implicit vs explicit wait locating the same element, 3 rounds each | Both about 5.0–5.3 s |

### What the results show

* Exercise 1 is a good example of a limitation: the implicit wait found the
  `enableAfter` button immediately, because the button is in the page from the
  start – it was simply still **disabled**. An implicit wait only waits for an
  element to exist.
* In Task 01 the explicit waits waited for the right condition for each
  button: clickable, changed colour (`text-danger` class) and visible.
* In Task 02 both methods took about 5 seconds, because both waited for the
  same element that the page adds after about 5 seconds. The difference
  between them is in how they work, not in speed.

## Output

* `Output/results/<task>-output.txt` – full console output with date, time and versions.
* `Output/screenshots/` – browser screenshots from each script, plus `<task>-console.png`.
