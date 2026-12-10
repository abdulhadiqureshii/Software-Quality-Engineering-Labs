# Lab 06 – Taking Screenshots

**Manual:** `SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf`

The lab covers `driver.save_screenshot()`, `get_screenshot_as_base64()`,
`get_screenshot_as_png()`, element screenshots with `element.screenshot()`,
and saving evidence automatically when a `unittest` test fails.

## Tasks

| Folder | Manual item | What it does | Result |
|---|---|---|---|
| `Exercises/Exercise-01` | Exercise 1 | Wikipedia browser screenshot + Base64 / PNG bytes | Saved |
| `Exercises/Exercise-02` | Exercise 2 | Screenshot of only the Google logo (`id="hplogo"`, still valid) | Saved |
| `Exercises/Exercise-03` | Exercise 3 | unittest: screenshot only if the title check fails | Test passed, so no failure image (expected) |
| `Tasks/Task-01` | Lab Task 1 | Screenshots of 3 websites: SMIU, Python.org, Wikipedia | 3 images saved |
| `Tasks/Task-02` | Lab Task 2 | Screenshot of only the header of python.org (`header.main-header`) | Saved + full page for comparison |
| `Tasks/Task-03` | Lab Task 3 | Base test class saves a **timestamped** screenshot on every failure | 2 tests pass, 1 fails on purpose → `task-03-FAIL-…-<timestamp>.png` |

### About the failure in Task 03

Task 03 must prove that a screenshot is taken *when a test fails*, so the suite
contains one test that expects a wrong page title on purpose. The run ends with
`FAILED (failures=1)` and exit code 1 – that is the intended demonstration, and
the failure screenshot it produced is in `Output/screenshots/`.

## Output

* `Output/results/<task>-output.txt` – full console output with date, time and versions.
* `Output/screenshots/` – every PNG produced by the scripts, plus `<task>-console.png`
  images of the captured console output.
