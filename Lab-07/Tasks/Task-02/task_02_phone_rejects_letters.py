"""
Lab 07 - Task 02  (manual: Lab Task 20)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_07_Form_Validation_Hassan_Raza.pdf - Lab Tasks, page 2

"Validate that the phone number field does not accept alphabetical
characters."

Test design:
  * All OTHER required fields are filled with valid data, so the phone field
    is the only thing that can make the form fail.
  * Negative test: type 10 letters into Mobile and submit.
      - Does the field keep the letters? (recorded as an observation)
      - Is the form rejected and the field marked invalid? (the check)
  * Positive control: replace the letters with 10 digits; the field must
    then become valid. This proves the rejection was caused by the letters.
"""

from pathlib import Path
import time

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

URL = "https://demoqa.com/automation-practice-form"


def press(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


def phone_state(driver, phone):
    return driver.execute_script(
        "const e = arguments[0]; return {value: e.value, valid: e.validity.valid,"
        " message: e.validationMessage, border: getComputedStyle(e).borderColor,"
        " pattern: e.pattern, maxlength: e.maxLength};", phone)


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get(URL)

    # Fill every other required field with valid data
    driver.find_element(By.ID, "firstName").send_keys("Abdul Hadi")
    driver.find_element(By.ID, "lastName").send_keys("Qureshi")
    press(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))

    phone = driver.find_element(By.ID, "userNumber")
    letters = "abcdefghij"
    phone.send_keys(letters)
    press(driver, driver.find_element(By.ID, "submit"))
    time.sleep(1)

    state = phone_state(driver, phone)
    modal = any(e.is_displayed() for e in
                driver.find_elements(By.ID, "example-modal-sizes-title-lg"))
    print("NEGATIVE TEST - letters typed :", letters)
    print("  Value kept in the field     :", repr(state["value"]))
    print("  Field rules (pattern/max)   :", state["pattern"], "/", state["maxlength"])
    print("  Field valid after submit?   :", state["valid"])
    print("  Browser validation message  :", state["message"])
    print("  Field border colour         :", state["border"])
    print("  Form submitted (pop-up)?    :", modal)
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", phone)
    driver.save_screenshot(str(SHOTS / "task-02-letters-rejected.png"))
    print("  Screenshot saved            : task-02-letters-rejected.png")

    if any(ch.isalpha() for ch in state["value"]):
        print("  Observation: the box lets letters be TYPED, but the form")
        print("  does not accept them - submission is blocked and the field is invalid.")
    rejected = (not state["valid"]) and (not modal)

    # Positive control: 10 digits must be accepted
    phone.clear()
    phone.send_keys("0300123456")
    time.sleep(1)  # the border colour animates from red to green; wait for it to finish
    digits = phone_state(driver, phone)
    print()
    print("POSITIVE CONTROL - digits typed: 0300123456")
    print("  Field valid?                :", digits["valid"])
    print("  Field border colour         :", digits["border"])
    driver.save_screenshot(str(SHOTS / "task-02-digits-accepted.png"))
    print("  Screenshot saved            : task-02-digits-accepted.png")

    print()
    verdict = "PASS" if (rejected and digits["valid"]) else "FAIL"
    print("RESULT:", verdict, "- alphabetical input is not accepted by the phone field."
          if verdict == "PASS" else "- letters were accepted by the form.")
    assert verdict == "PASS"
finally:
    driver.quit()
