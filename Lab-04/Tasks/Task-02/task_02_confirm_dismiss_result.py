"""
Lab 04 - Task 02: Capture the page result after dismissing a confirm dialog
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf - Lab Task 2, page 3

"After dismissing a confirm dialog, capture and print the result text shown
on the page."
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
    print("Confirm dialog text:", confirm.text)
    confirm.dismiss()
    print("Confirm dialog dismissed (Cancel).")

    result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult")))
    print("Result text on page:", result.text)

    expected = "You selected Cancel"
    print("Expected text      :", expected)
    print("Verification       :", "PASS" if result.text.strip() == expected else "FAIL")
    assert result.text.strip() == expected

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", result)
    driver.save_screenshot(str(SHOTS / "task-02-output.png"))
    print("Screenshot saved: task-02-output.png")
finally:
    driver.quit()
