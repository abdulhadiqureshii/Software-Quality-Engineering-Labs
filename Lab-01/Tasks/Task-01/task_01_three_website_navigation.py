"""
Lab 01 - Task 01  (manual: Exercise 3 - Three Website Navigation)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_01.pdf - Section 9, page 6

Steps (from the manual):
  1. Launch Chrome using Selenium.
  2. Open three different websites of your choice.
  3. Print the title and current URL of each website.
  4. Use back() twice and print the current page title.
  5. Use forward() once and print the current page title.
  6. Close the browser using quit().
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

WEBSITES = [
    "https://www.smiu.edu.pk",     # my university
    "https://www.python.org",
    "https://www.selenium.dev",
]


def wait_until_loaded(driver, seconds=20):
    end = time.time() + seconds
    while time.time() < end:
        if driver.execute_script("return document.readyState") == "complete":
            return
        time.sleep(0.25)


driver = webdriver.Chrome()
try:
    # Steps 2-3: open three websites and print title + URL of each
    for number, url in enumerate(WEBSITES, start=1):
        driver.get(url)
        wait_until_loaded(driver)
        print(f"Website {number} -> Title: {driver.title}")
        print(f"Website {number} -> URL  : {driver.current_url}")
        driver.save_screenshot(str(SHOTS / f"task-01-website-{number}.png"))

    # Step 4: back() twice, then print the title
    driver.back()
    wait_until_loaded(driver)
    driver.back()
    wait_until_loaded(driver)
    print("After back() twice  -> Title:", driver.title)
    print("After back() twice  -> URL  :", driver.current_url)

    # Step 5: forward() once, then print the title
    driver.forward()
    wait_until_loaded(driver)
    print("After forward() once -> Title:", driver.title)
    print("After forward() once -> URL  :", driver.current_url)

    driver.save_screenshot(str(SHOTS / "task-01-output.png"))
    print("Screenshots saved: task-01-website-1/2/3.png, task-01-output.png")
finally:
    # Step 6: close the browser
    driver.quit()
    print("Browser closed with quit().")
