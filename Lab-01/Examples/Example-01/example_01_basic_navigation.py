"""
Lab 01 - Example 1: Basic Browser Launch & Navigation
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_01.pdf - Section 6 "Example 1", pages 3-5

Opens Google, navigates to Wikipedia, goes Back and Forward, refreshes,
and closes the browser - the same steps as the manual's complete program.
A browser screenshot is saved before the browser closes.
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()

# Open Google
driver.get("https://www.google.com")
print("Title:", driver.title)
time.sleep(2)

# Navigate to Wikipedia
driver.get("https://www.wikipedia.org")
print("Title:", driver.title)
time.sleep(2)

# Go Back
driver.back()
print("After Back:", driver.title)
time.sleep(2)

# Go Forward
driver.forward()
print("After Forward:", driver.title)
time.sleep(2)

# Refresh
driver.refresh()
print("After Refresh:", driver.title)
time.sleep(2)

driver.save_screenshot(str(SHOTS / "example-01-output.png"))
print("Screenshot saved: example-01-output.png")

# Close the browser
driver.quit()
