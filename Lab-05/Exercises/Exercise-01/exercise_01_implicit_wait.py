"""
Lab 05 - Exercise 1: Implicit Wait
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf - Exercise 1, page 2

Applies a 10-second implicit wait globally, opens DemoQA's Dynamic
Properties page and finds the "enableAfter" button.
"""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    # Apply a 10-second implicit wait globally.
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")

    # This button becomes available after a delay.
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)
    print("Enabled at the moment it was found:", btn.is_enabled())

    driver.save_screenshot(str(SHOTS / "exercise-01-output.png"))
    print("Screenshot saved: exercise-01-output.png")
finally:
    driver.quit()
