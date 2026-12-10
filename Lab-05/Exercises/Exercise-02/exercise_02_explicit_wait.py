"""
Lab 05 - Exercise 2: Explicit Wait with Expected Conditions
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf - Exercise 2, pages 2-3

Waits until "enableAfter" is clickable and clicks it, then waits until the
"colorChange" element is visible.
"""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    # Wait until the button is visible and enabled.
    btn = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", btn)
    btn.click()
    print("Button clicked after it became clickable.")

    # Wait until the color-change element is visible.
    elem = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color change element visible:", elem.text)

    driver.save_screenshot(str(SHOTS / "exercise-02-output.png"))
    print("Screenshot saved: exercise-02-output.png")
finally:
    driver.quit()
