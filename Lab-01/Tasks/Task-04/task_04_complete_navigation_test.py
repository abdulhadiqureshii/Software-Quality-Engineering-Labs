"""
Lab 01 - Task 04  (manual: Exercise 6 - Complete Navigation Test)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_01.pdf - Section 9, pages 6-7

Steps (from the manual):
  1. Launch Chrome and maximize the browser window.
  2. Open the first website and print its title and current URL.
  3. Navigate to a second website and print its title and current URL.
  4. Use back() and print the current title.
  5. Use forward() and print the current title.
  6. Refresh the page and print the title again.
  7. Close the browser using quit().
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

FIRST = "https://www.python.org"
SECOND = "https://docs.python.org/3/"


def wait_until_loaded(driver, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        if driver.execute_script("return document.readyState") == "complete":
            return
        time.sleep(0.25)


driver = webdriver.Chrome()
try:
    # Step 1
    driver.maximize_window()

    # Step 2
    driver.get(FIRST)
    wait_until_loaded(driver)
    print("First website  -> Title:", driver.title)
    print("First website  -> URL  :", driver.current_url)

    # Step 3
    driver.get(SECOND)
    wait_until_loaded(driver)
    print("Second website -> Title:", driver.title)
    print("Second website -> URL  :", driver.current_url)

    # Step 4
    driver.back()
    wait_until_loaded(driver)
    print("After back()   -> Title:", driver.title)

    # Step 5
    driver.forward()
    wait_until_loaded(driver)
    print("After forward()-> Title:", driver.title)

    # Step 6
    driver.refresh()
    wait_until_loaded(driver)
    print("After refresh()-> Title:", driver.title)

    driver.save_screenshot(str(SHOTS / "task-04-output.png"))
    print("Screenshot saved: task-04-output.png")
finally:
    # Step 7
    driver.quit()
    print("Browser closed with quit().")
