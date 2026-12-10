"""
Lab 06 - Exercise 2: Element Screenshot
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf - Exercise 2, pages 2-3

Locates the Google logo and saves a screenshot of only that element.
The manual's locator (ID "hplogo") was checked in DevTools on the live page
on 10 Dec 2026 and is still valid.
"""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.google.com")

    # Locate the logo element (locator verified in DevTools).
    logo = driver.find_element(By.ID, "hplogo")
    path = SHOTS / "exercise-02-google_logo.png"
    logo.screenshot(str(path))
    print("Element screenshot saved:", path.name)
    print("Element size (px):", logo.size["width"], "x", logo.size["height"])
finally:
    driver.quit()
