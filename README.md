# Software Quality Engineering – Lab Work

| | |
|---|---|
| **Course Name** | Software Quality Engineering |
| **Student Name** | Abdul Hadi Qureshi |
| **Registration Number** | CSC-23F-115 |
| **Semester and Section** | 7th Semester – CS7B |
| **Lab Instructor** | Hassan Raza |
| **University** | Sindh Madressatul Islam University (SMIU), Karachi |

This repository contains all of my Software Quality Engineering lab work for the
semester, organised by lab. Each lab has its own `Tasks/` folder (one folder per
task), and an `Output/` folder with the screenshots and results produced when the
work was run.

Lab 02 is a manual-testing lab (bug hunting, defect reports, severity and priority on
SauceDemo). Labs 01 and 03–07 automate the browser with **Python + Selenium
WebDriver**. All runs were made against the live websites named in each lab.

## Completed labs

| Lab | Topic | What it covers | Tasks |
|---|---|---|---|
| [Lab-01](Lab-01) | Launch Browser & Navigate URLs | Start Chrome from Python, `get`, `title`, `current_url`, `back`, `forward`, `refresh`, `quit` | 4 tasks + 2 examples |
| [Lab-02](Lab-02) | Defect Life Cycle, Bug Reporting, Severity & Priority | Exploratory bug hunting on SauceDemo, classifying defects, formal bug reports, triage and retest | 4 tasks + 2 exercises |
| [Lab-03](Lab-03) | Interacting with Form Elements | Text input, clear, Enter key, checkboxes, radio buttons, `Select` dropdowns | 4 tasks + 2 examples |
| [Lab-04](Lab-04) | Handling Alerts & Pop-ups | JavaScript alert, confirm and prompt dialogs with `switch_to.alert` | 3 tasks + 3 exercises |
| [Lab-05](Lab-05) | Waiting Mechanisms (Basic) | Implicit wait, explicit `WebDriverWait` + expected conditions, timing comparison | 2 tasks + 2 exercises |
| [Lab-06](Lab-06) | Taking Screenshots | Browser, element and Base64/PNG screenshots; automatic timestamped screenshots on test failure | 3 tasks + 3 exercises |
| [Lab-07](Lab-07) | Form Validation using Selenium | Required fields, email format, phone input, password confirmation | 3 tasks + 2 exercises |

Each lab folder has its own `README.md` explaining every task, the manual item it
comes from, and the result.

## Repository structure

```
Software-Quality-Engineering-Labs/
├── README.md
├── requirements.txt
├── tools/
│   └── record_run.py          # runs a script and saves its console output + console image
├── Lab-01/
│   ├── README.md
│   ├── Tasks/
│   │   ├── Task-01/ … Task-04/
│   ├── Examples/              # worked examples from the manual
│   └── Output/
│       ├── screenshots/
│       └── results/
├── Lab-02/
│   ├── Tasks/Task-01/ … Task-04/
│   ├── Exercises/Exercise-01/, Exercise-02/
│   ├── Conclusion.md
│   └── Output/screenshots/, results/
├── Lab-03/ … Lab-07/          # same layout
```

## Output files

In every lab:

* `Output/screenshots/task-NN-output.png` – browser screenshot saved by the task script
  (some tasks save more than one, named after what they show).
* `Output/screenshots/task-NN-console.png` – image of the task's console output.
* `Output/results/task-NN-output.txt` – full console output with the date and time of the
  run and the versions used (Python 3.12.10, Selenium 4.54.0, Chrome 158, Windows 11).

## How to run

```powershell
python -m pip install -r requirements.txt
cd Lab-01/Tasks/Task-01
python task_01_three_website_navigation.py
```

To run a script and save its console output into the lab's `Output/` folder:

```powershell
python tools/record_run.py Lab-01/Tasks/Task-01/task_01_three_website_navigation.py
```

## Notes

* **Lab 03, Example 1:** on the day of the run Google answered the automated browser with
  its "unusual traffic" page, so the script repeats the same steps on DuckDuckGo
  (details in Lab-03/README.md).
* **Lab 06, Task 03** fails one test on purpose to show the automatic failure screenshot;
  that run ends with `FAILED (failures=1)` by design.
* **Lab 07, Task 03:** the DemoQA form has no password fields, so the password-confirmation
  test uses the public practice page at practice.expandtesting.com/register.
