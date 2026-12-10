"""Run one lab script and keep an honest record of what happened.

Usage (from the repository root):
    python tools/record_run.py Lab-01/Tasks/Task-01/task_01_three_website_navigation.py

What it does:
  1. Runs the script with the same Python, from the script's own folder.
  2. Saves the full console output (stdout + stderr), the run time, the tool
     versions and the exit code to   Lab-XX/Output/results/<task>-output.txt
  3. Renders that same captured text as an image to
     Lab-XX/Output/screenshots/<task>-console.png
     (the console image is a picture of the captured text, nothing is edited).

The browser screenshots themselves are saved by each lab script.
"""

import html
import os
import platform
import re
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

STUDENT_NAME = "Abdul Hadi Qureshi"
STUDENT_ID = "CSC-23F-115"

REPO = Path(__file__).resolve().parents[1]


def chrome_version():
    app_dir = Path(r"C:\Program Files\Google\Chrome\Application")
    if app_dir.exists():
        versions = [p.name for p in app_dir.iterdir() if re.fullmatch(r"\d+(\.\d+){3}", p.name)]
        if versions:
            return max(versions, key=lambda v: tuple(int(x) for x in v.split(".")))
    return "unknown"


def selenium_version():
    try:
        import selenium
        return selenium.__version__
    except ImportError:
        return "not installed"


def task_id(script: Path) -> str:
    # Lab-01/Tasks/Task-01/x.py -> task-01 ; Lab-04/Exercises/Exercise-02/x.py -> exercise-02
    return script.parent.name.lower()


def render_console_png(text: str, title: str, out_png: Path):
    from selenium import webdriver
    from selenium.webdriver.common.by import By

    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
      body {{ margin:0; background:#ffffff; font-family:Segoe UI,Arial,sans-serif; }}
      #term {{ display:inline-block; min-width:900px; max-width:1500px; margin:0;
              background:#0c0c0c; border-radius:8px; overflow:hidden; }}
      #bar {{ background:#2b2b2b; color:#dcdcdc; font-size:13px; padding:7px 12px; }}
      pre {{ margin:0; padding:14px 16px; color:#cccccc; font:14px/1.45 Consolas,monospace;
             white-space:pre-wrap; word-break:break-word; }}
    </style></head><body><div id="term"><div id="bar">{html.escape(title)}</div>
    <pre>{html.escape(text)}</pre></div></body></html>"""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False, encoding="utf-8") as fh:
        fh.write(page)
        tmp = Path(fh.name)
    opts = webdriver.ChromeOptions()
    opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1600,4000")
    driver = webdriver.Chrome(options=opts)
    try:
        driver.get(tmp.as_uri())
        driver.find_element(By.ID, "term").screenshot(str(out_png))
    finally:
        driver.quit()
        tmp.unlink(missing_ok=True)


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    script = (REPO / sys.argv[1]).resolve()
    extra_args = sys.argv[2:]
    lab_dir = next(p for p in script.parents if p.name.startswith("Lab-"))
    tid = task_id(script)
    results = lab_dir / "Output" / "results"
    shots = lab_dir / "Output" / "screenshots"
    results.mkdir(parents=True, exist_ok=True)
    shots.mkdir(parents=True, exist_ok=True)

    started = datetime.now().astimezone()
    # stdout and stderr go into ONE stream, unbuffered, so lines keep the exact
    # order in which they appeared on the terminal.
    proc = subprocess.run(
        [sys.executable, "-u", script.name, *extra_args],
        cwd=script.parent,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        env={**os.environ, "PYTHONUNBUFFERED": "1", "PYTHONIOENCODING": "utf-8"},
    )
    finished = datetime.now().astimezone()

    console = (proc.stdout or "").strip("\n")
    verdict = "completed (exit 0)" if proc.returncode == 0 else f"ended with exit code {proc.returncode}"
    rel = script.relative_to(REPO).as_posix()

    header = "\n".join([
        f"Software Quality Engineering - {lab_dir.name} / {script.parent.name}",
        f"Student : {STUDENT_NAME} ({STUDENT_ID})",
        f"Script  : {rel}",
        f"Run at  : {started:%Y-%m-%d %H:%M:%S} (local time, UTC{started:%z})",
        f"Duration: {(finished - started).total_seconds():.1f} s",
        f"Python {platform.python_version()} | Selenium {selenium_version()} | "
        f"Chrome {chrome_version()} | {platform.system()} {platform.release()}",
        f"Command : python -u {script.name}{' ' + ' '.join(extra_args) if extra_args else ''}",
    ])
    record = f"{header}\n{'-' * 30} console output {'-' * 30}\n{console}\n{'-' * 30} {verdict} {'-' * 30}\n"

    out_txt = results / f"{tid}-output.txt"
    out_txt.write_text(record, encoding="utf-8")
    out_png = shots / f"{tid}-console.png"
    render_console_png(
        f"PS {script.parent}> python -u {script.name}\n{console}\n\n[{verdict}]",
        f"Terminal - {lab_dir.name} {script.parent.name} - {STUDENT_NAME} ({STUDENT_ID}) - "
        f"{started:%Y-%m-%d %H:%M}",
        out_png,
    )
    print(f"{rel}: {verdict}")
    print(f"  results -> {out_txt.relative_to(REPO).as_posix()}")
    print(f"  console -> {out_png.relative_to(REPO).as_posix()}")
    sys.exit(proc.returncode)


if __name__ == "__main__":
    main()
