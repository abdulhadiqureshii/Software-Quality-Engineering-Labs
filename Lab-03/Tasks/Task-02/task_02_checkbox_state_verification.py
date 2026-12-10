"""
Lab 03 - Task 02  (manual: Exercise 4 - Checkbox State Verification)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_03_Interacting_with_Form_Elements.pdf - Exercise 4, page 4

"Locate a checkbox and record its initial state with is_selected(). Click
it, verify the new state, click it again, and verify that it returns to its
original state. Do not assume its initial state."
"""

from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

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
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    checkbox = driver.find_element(By.ID, "hobbies-checkbox-2")          # "Reading"
    label = driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-2']")

    initial = checkbox.is_selected()
    print("Checkbox          :", label.text)
    print("Initial state     :", initial)

    click(driver, label)
    after_first = checkbox.is_selected()
    print("After 1st click   :", after_first, "->", "changed" if after_first != initial else "NOT changed")
    driver.save_screenshot(str(SHOTS / "task-02-after-first-click.png"))

    click(driver, label)
    after_second = checkbox.is_selected()
    print("After 2nd click   :", after_second, "->",
          "back to original" if after_second == initial else "NOT back to original")
    driver.save_screenshot(str(SHOTS / "task-02-output.png"))

    passed = (after_first != initial) and (after_second == initial)
    print("RESULT:", "PASS" if passed else "FAIL")
    print("Screenshots saved: task-02-after-first-click.png, task-02-output.png")
    assert passed
finally:
    driver.quit()
