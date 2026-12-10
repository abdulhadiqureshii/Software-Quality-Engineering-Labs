# Lab 01 – Launch Browser & Navigate URLs

**Manual:** `SQE_Lab_01.pdf` (Software Quality Engineering – Lab 01, Hassan Raza)
**Tools:** Python 3, Selenium WebDriver, Google Chrome

The lab covers starting Chrome from Python, opening pages with `driver.get()`,
reading `driver.title` and `driver.current_url`, moving through history with
`back()` / `forward()`, reloading with `refresh()` and closing with `quit()`.

## Tasks

The manual asks for the four programs of **Exercises 3–6** to be submitted; the
two worked examples were also run and are kept in `Examples/`.

| Folder | Manual item | What it does | Result |
|---|---|---|---|
| `Examples/Example-01` | Example 1 | Google → Wikipedia → Back → Forward → Refresh | Ran OK |
| `Examples/Example-02` | Example 2 | Maximize, open python.org, print URL + title | Ran OK |
| `Tasks/Task-01` | Exercise 3 | Three websites (SMIU, Python, Selenium), back ×2, forward ×1 | Ran OK |
| `Tasks/Task-02` | Exercise 4 | Three Wikipedia pages in sequence, back ×2, forward ×1 | Ran OK |
| `Tasks/Task-03` | Exercise 5 | Compare page title before and after `refresh()` | Title stayed the same |
| `Tasks/Task-04` | Exercise 6 | Complete navigation test (maximize, 2 sites, back, forward, refresh) | Ran OK |

## Output

* `Output/results/<task>-output.txt` – full console output of each run, with date, time and tool versions.
* `Output/screenshots/<task>-output.png` – browser screenshot taken by the script.
* `Output/screenshots/<task>-console.png` – image of the captured console output.

## How to run

```powershell
python -m pip install -U selenium
cd Lab-01/Tasks/Task-01
python task_01_three_website_navigation.py
```
