"""
Lab 04 - Exercise 2: Confirm Dialog (dismiss)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf - Exercise 2, pages 2-3

Triggers the confirmation dialog, reads its text, presses Cancel with
dismiss() and reads the response shown on the page.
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
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")
    wait = WebDriverWait(driver, 10)

    click(driver, wait.until(EC.presence_of_element_located((By.ID, "confirmButton"))))
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)
    confirm.dismiss()  # Click Cancel

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Page result:", result.text)

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", result)
    driver.save_screenshot(str(SHOTS / "exercise-02-output.png"))
    print("Screenshot saved: exercise-02-output.png")
finally:
    driver.quit()
