"""
Lab 01 - Example 2: Maximize Window & Read Page Info
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_01.pdf - Section 8 "Example 2", pages 5-6

Opens Chrome maximized, loads python.org, prints the current URL and the
page title, saves a screenshot and closes the browser.
"""

from pathlib import Path

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://www.python.org")

print("Current URL:", driver.current_url)
print("Page Title:", driver.title)

driver.save_screenshot(str(SHOTS / "example-02-output.png"))
print("Screenshot saved: example-02-output.png")

driver.quit()
