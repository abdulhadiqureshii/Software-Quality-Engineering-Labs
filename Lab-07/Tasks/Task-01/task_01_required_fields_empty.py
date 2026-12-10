"""
Lab 07 - Task 01  (manual: Lab Task 19)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_07_Form_Validation_Hassan_Raza.pdf - Lab Tasks, page 2

"Test the registration form at demoqa.com with all required fields empty
and verify error messages."

DemoQA marks the required fields with the HTML 'required' attribute. When
the empty form is submitted, the browser refuses to submit, every required
field becomes invalid, its border turns red, and the browser provides its
native validation message. This script checks all of that for each
required field, and also checks that the success pop-up did NOT appear.
"""

from pathlib import Path
import time

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

URL = "https://demoqa.com/automation-practice-form"

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get(URL)

    form = driver.find_element(By.ID, "userForm")
    required = driver.execute_script(
        "return Array.from(arguments[0].querySelectorAll('[required]'))"
        ".map(e => e.id);", form)
    print("Required fields found on the form:", ", ".join(required))

    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
    try:
        submit_btn.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(1)

    print()
    print(f"{'Field':<16}{'Valid?':<8}{'Colour':<36}Browser validation message")
    all_flagged = True
    for field_id in required:
        field = driver.find_element(By.ID, field_id)
        valid = driver.execute_script("return arguments[0].validity.valid;", field)
        message = field.get_attribute("validationMessage")
        if field.get_attribute("type") == "radio":
            # Radio inputs are hidden behind styled labels; read the label colour.
            label = driver.find_element(By.CSS_SELECTOR, f"label[for='{field_id}']")
            colour = label.value_of_css_property("color") + " (label text)"
        else:
            colour = field.value_of_css_property("border-color") + " (border)"
        print(f"{field_id:<16}{str(valid):<8}{colour:<36}{message}")
        if valid or not message:
            all_flagged = False

    modal_shown = any(e.is_displayed() for e in
                      driver.find_elements(By.ID, "example-modal-sizes-title-lg"))
    print()
    print("Form submitted / success pop-up shown:", modal_shown)
    print("Every required field flagged with an error:", all_flagged)
    verdict = "PASS" if (all_flagged and not modal_shown) else "FAIL"
    print("RESULT:", verdict)

    driver.execute_script("window.scrollTo(0, 0);")
    driver.execute_script("arguments[0].scrollIntoView({block: 'start'});", form)
    driver.save_screenshot(str(SHOTS / "task-01-output.png"))
    print("Screenshot saved: task-01-output.png")
    assert verdict == "PASS"
finally:
    driver.quit()
