"""
Lab 07 - Exercise 1: Required Field Validation (border colour)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_07_Form_Validation_Hassan_Raza.pdf - Exercise 1, page 1

Opens the DemoQA practice form, submits it empty, then reads the CSS
border-color of the First Name field (the manual expects red).
"""

from pathlib import Path
import time

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    # Attempt to submit without filling required fields
    submit_btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
    try:
        submit_btn.click()
    except ElementClickInterceptedException:  # an ad/footer can cover the button
        driver.execute_script("arguments[0].click();", submit_btn)
    time.sleep(1)

    # Inspect the first-name field's border color
    first_name = driver.find_element(By.ID, "firstName")
    border_color = first_name.value_of_css_property("border-color")
    print("Border color (should be red):", border_color)

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", first_name)
    driver.save_screenshot(str(SHOTS / "exercise-01-output.png"))
    print("Screenshot saved: exercise-01-output.png")
finally:
    driver.quit()
