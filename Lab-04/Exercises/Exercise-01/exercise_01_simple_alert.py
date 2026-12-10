"""
Lab 04 - Exercise 1: Simple Alert (accept)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf - Exercise 1, page 2

Opens the DemoQA Alerts page, triggers the simple alert, reads its message
and accepts it.
"""

from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


def click(driver, element):
    """DemoQA shows ads that can cover buttons, so scroll first and fall back to a JS click."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")
    wait = WebDriverWait(driver, 10)

    # Trigger the simple JavaScript alert.
    click(driver, wait.until(EC.presence_of_element_located((By.ID, "alertButton"))))

    # Wait until the alert exists, then switch to it.
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Alert text:", alert.text)
    alert.accept()  # Click OK
    print("Alert accepted.")

    driver.save_screenshot(str(SHOTS / "exercise-01-output.png"))
    print("Screenshot saved: exercise-01-output.png")
finally:
    driver.quit()
