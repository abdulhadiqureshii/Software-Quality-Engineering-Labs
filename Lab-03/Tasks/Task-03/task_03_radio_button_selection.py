"""
Lab 03 - Task 03  (manual: Exercise 5 - Radio Button Selection)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_03_Interacting_with_Form_Elements.pdf - Exercise 5, page 4

"Locate the available gender radio options. Select one option, verify its
selected state where possible, then select another option and observe that
only one option in the same group remains selected."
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


def show_group(driver):
    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    states = {driver.find_element(By.CSS_SELECTOR, f"label[for='{r.get_attribute('id')}']").text:
              r.is_selected() for r in radios}
    print("   Group state:", states)
    return states


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    radios = driver.find_elements(By.CSS_SELECTOR, "input[name='gender']")
    print("Gender options found:", len(radios))
    show_group(driver)

    print("Select 'Male'")
    click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    first = show_group(driver)

    print("Select 'Female'")
    click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='gender-radio-2']"))
    second = show_group(driver)
    driver.save_screenshot(str(SHOTS / "task-03-output.png"))

    only_one = sum(second.values()) == 1
    print("Male selected after 1st choice              :", first.get("Male"))
    print("Female selected after 2nd choice            :", second.get("Female"))
    print("Male automatically unselected               :", not second.get("Male"))
    print("Only one option selected in the group       :", only_one)
    passed = first.get("Male") and second.get("Female") and not second.get("Male") and only_one
    print("RESULT:", "PASS" if passed else "FAIL")
    print("Screenshot saved: task-03-output.png")
    assert passed
finally:
    driver.quit()
