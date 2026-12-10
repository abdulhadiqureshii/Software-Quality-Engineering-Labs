"""
Lab 07 - Exercise 2: Email Format Validation
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_07_Form_Validation_Hassan_Raza.pdf - Exercise 2, pages 1-2

Types four invalid emails and one valid one into the DemoQA email field and
prints the browser's own validationMessage for each (test data copied from
the manual).
"""

from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

invalid_emails = [
    "notanemail",
    "missing@",
    "@nodomain.com",
    "user@.com",
]
valid_email = "test@example.com"

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    email_field = driver.find_element(By.ID, "userEmail")
    submit_btn = driver.find_element(By.ID, "submit")

    def press_submit():
        driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
        try:
            submit_btn.click()
        except ElementClickInterceptedException:
            driver.execute_script("arguments[0].click();", submit_btn)

    for email in invalid_emails:
        email_field.clear()
        email_field.send_keys(email)
        press_submit()
        # Read the browser's built-in validation message
        validation_msg = email_field.get_attribute("validationMessage")
        print(f"Email: {email} -> Validation: {validation_msg}")

    # Enter a valid-format email value
    email_field.clear()
    email_field.send_keys(valid_email)
    print("Valid-format email entered:", email_field.get_attribute("value"))
    print("Validation message for valid email:",
          repr(email_field.get_attribute("validationMessage")), "(empty = accepted)")

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", email_field)
    driver.save_screenshot(str(SHOTS / "exercise-02-output.png"))
    print("Screenshot saved: exercise-02-output.png")
finally:
    driver.quit()
