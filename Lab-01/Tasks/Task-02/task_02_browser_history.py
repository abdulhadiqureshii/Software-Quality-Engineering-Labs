"""
Lab 01 - Task 02  (manual: Exercise 4 - Browser History)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_01.pdf - Section 9, page 6

Steps (from the manual):
  1. Launch Chrome.
  2. Open three different web pages in sequence.
  3. Use back() twice.
  4. Print the current page title after the Back operations.
  5. Use forward() once.
  6. Print the current page title again.
  7. Close the browser.
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

PAGES = [
    "https://en.wikipedia.org/wiki/Software_testing",
    "https://en.wikipedia.org/wiki/Software_quality",
    "https://en.wikipedia.org/wiki/Selenium_(software)",
]


def wait_until_loaded(driver, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        if driver.execute_script("return document.readyState") == "complete":
            return
        time.sleep(0.25)


driver = webdriver.Chrome()
try:
    # Step 2: three pages in sequence
    for number, url in enumerate(PAGES, start=1):
        driver.get(url)
        wait_until_loaded(driver)
        print(f"Opened page {number}: {driver.title}")

    # Steps 3-4: back() twice, then print the title
    driver.back()
    wait_until_loaded(driver)
    driver.back()
    wait_until_loaded(driver)
    print("Title after back() twice  :", driver.title)
    driver.save_screenshot(str(SHOTS / "task-02-after-back.png"))

    # Steps 5-6: forward() once, then print the title
    driver.forward()
    wait_until_loaded(driver)
    print("Title after forward() once:", driver.title)
    driver.save_screenshot(str(SHOTS / "task-02-output.png"))
    print("Screenshots saved: task-02-after-back.png, task-02-output.png")
finally:
    # Step 7: close the browser
    driver.quit()
    print("Browser closed.")
