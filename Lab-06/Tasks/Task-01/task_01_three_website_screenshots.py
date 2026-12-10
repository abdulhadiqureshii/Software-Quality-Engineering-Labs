"""
Lab 06 - Task 01: Screenshot of three different websites
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf - Lab Task 1, page 3

"Write a script that navigates to 3 different websites and saves a
screenshot for each."
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

WEBSITES = {
    "smiu": "https://www.smiu.edu.pk",
    "python": "https://www.python.org",
    "wikipedia": "https://www.wikipedia.org",
}


def wait_until_loaded(driver, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        if driver.execute_script("return document.readyState") == "complete":
            return
        time.sleep(0.25)


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    for number, (name, url) in enumerate(WEBSITES.items(), start=1):
        driver.get(url)
        wait_until_loaded(driver)
        time.sleep(1)  # let images and fonts finish painting
        path = SHOTS / f"task-01-{number}-{name}.png"
        saved = driver.save_screenshot(str(path))
        print(f"{number}. {driver.title}")
        print(f"   URL  : {driver.current_url}")
        print(f"   Saved: {path.name} ({'OK' if saved and path.exists() else 'FAILED'})")
    print("All 3 screenshots saved.")
finally:
    driver.quit()
