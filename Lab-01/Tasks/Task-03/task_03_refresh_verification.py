"""
Lab 01 - Task 03  (manual: Exercise 5 - Refresh Verification)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_01.pdf - Section 9, page 6

Steps (from the manual):
  1. Launch Chrome and open a website of your choice.
  2. Store the page title in a variable before refresh.
  3. Refresh the page using refresh().
  4. Store the page title again after refresh.
  5. Compare the two titles.
  6. Print whether the title remained the same before and after refresh.
  7. Close the browser.
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

URL = "https://www.selenium.dev"


def wait_until_loaded(driver, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        if driver.execute_script("return document.readyState") == "complete":
            return
        time.sleep(0.25)


driver = webdriver.Chrome()
try:
    # Step 1
    driver.get(URL)
    wait_until_loaded(driver)

    # Step 2
    title_before = driver.title
    print("Title before refresh:", title_before)

    # Step 3
    driver.refresh()
    wait_until_loaded(driver)

    # Step 4
    title_after = driver.title
    print("Title after refresh :", title_after)

    # Steps 5-6
    if title_before == title_after:
        print("Result: the title remained the SAME before and after refresh.")
    else:
        print("Result: the title CHANGED after refresh.")

    driver.save_screenshot(str(SHOTS / "task-03-output.png"))
    print("Screenshot saved: task-03-output.png")
finally:
    # Step 7
    driver.quit()
    print("Browser closed.")
