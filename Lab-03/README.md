# Lab 03 – Interacting with Form Elements

**Manual:** `SQE_Lab_03_Interacting_with_Form_Elements.pdf`
**Websites tested:** https://demoqa.com/automation-practice-form, https://demoqa.com/select-menu

The lab covers typing into and clearing text inputs, submitting with the Enter
key, checking and verifying checkboxes and radio buttons with `is_selected()`,
and choosing options from a standard `<select>` with Selenium's `Select` class.

## Tasks

The manual asks for the four programs of **Exercises 3–6** to be submitted; the
two worked examples were also run and are kept in `Examples/`.

| Folder | Manual item | What it does | Result |
|---|---|---|---|
| `Examples/Example-01` | Example 1 | Type, clear, type again, press Enter, print results title | See note below |
| `Examples/Example-02` | Example 2 | Checkbox by ID and radio by label, state before/after | Both became selected |
| `Tasks/Task-01` | Exercise 3 | Fill name, email, gender, mobile and verify every value | All 5 values verified – PASS |
| `Tasks/Task-02` | Exercise 4 | Checkbox: record state, click, verify, click again, verify it returns | PASS |
| `Tasks/Task-03` | Exercise 5 | Select Male then Female; only one radio stays selected | PASS |
| `Tasks/Task-04` | Exercise 6 | Dropdown: select by visible text, index and value | Purple / Green / White – PASS |

### Note on Example 1

The manual's example uses Google. On the day of the run Google answered the
automated browser with its "unusual traffic" check page instead of search
results (saved as `example-01-google-blocked.png`). The script detects this,
says so in the output, and repeats the same steps on DuckDuckGo, whose search
field is also named `q`. The results title was
"Software Quality Engineering at DuckDuckGo".

## Output

* `Output/results/<task>-output.txt` – full console output with date, time and versions.
* `Output/screenshots/` – browser screenshots from each script, plus `<task>-console.png`.
