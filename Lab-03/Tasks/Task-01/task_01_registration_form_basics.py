"""
Lab 03 - Task 01  (manual: Exercise 3 - Registration Form Basics)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_03_Interacting_with_Form_Elements.pdf - Exercise 3, page 4

"Open the DemoQA practice form. Fill first name, last name, and email using
suitable locators. Select a gender option and enter a mobile number. Verify
the entered values before closing the browser."

The form is filled and verified but not submitted, as the exercise asks.
"""

from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

DATA = {
    "firstName": "Abdul Hadi",
    "lastName": "Qureshi",
    "userEmail": "abdulhadi.student@example.com",   # example address, not a real inbox
    "userNumber": "0300123456",                      # example 10-digit number
}

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    # Locators: ID for the text fields, CSS for the gender label
    for field_id, value in DATA.items():
        driver.find_element(By.ID, field_id).send_keys(value)

    male_label = driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", male_label)
    try:
        male_label.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", male_label)

    # Verify every entered value before closing the browser
    print(f"{'Field':<12}{'Expected':<32}{'Actual':<32}Match")
    all_ok = True
    for field_id, expected in DATA.items():
        actual = driver.find_element(By.ID, field_id).get_attribute("value")
        ok = actual == expected
        all_ok &= ok
        print(f"{field_id:<12}{expected:<32}{actual:<32}{'YES' if ok else 'NO'}")
    male_selected = driver.find_element(By.ID, "gender-radio-1").is_selected()
    all_ok &= male_selected
    print(f"{'gender':<12}{'Male selected':<32}{str(male_selected):<32}{'YES' if male_selected else 'NO'}")

    driver.save_screenshot(str(SHOTS / "task-01-output.png"))
    print("RESULT:", "PASS - all values entered correctly" if all_ok else "FAIL")
    print("Screenshot saved: task-01-output.png")
    assert all_ok
finally:
    driver.quit()
