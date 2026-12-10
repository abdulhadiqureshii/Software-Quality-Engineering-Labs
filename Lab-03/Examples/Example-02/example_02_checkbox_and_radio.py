"""
Lab 03 - Example 2: Checkboxes and Radio Buttons
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_03_Interacting_with_Form_Elements.pdf - Example 2, page 3

Manual: "Locate a checkbox by ID and a radio option by its label. Check the
checkbox state before clicking, then verify its state after the action. If a
direct click is intercepted because the input is visually hidden, its
associated label may be clickable. Confirm the resulting state with
is_selected()."

Page used: DemoQA practice form (Hobbies checkboxes, Gender radio buttons).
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
        return "normal click"
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)
        return "JavaScript click (normal click was intercepted)"


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    # Checkbox located by ID
    sports = driver.find_element(By.ID, "hobbies-checkbox-1")
    print("Checkbox 'Sports' selected BEFORE click:", sports.is_selected())
    how = click(driver, driver.find_element(By.CSS_SELECTOR, "label[for='hobbies-checkbox-1']"))
    print("Clicked its label using a", how)
    print("Checkbox 'Sports' selected AFTER click :", sports.is_selected())

    # Radio option located by its label
    male_label = driver.find_element(By.XPATH, "//label[text()='Male']")
    male_radio = driver.find_element(By.ID, male_label.get_attribute("for"))
    print("Radio 'Male' selected BEFORE click     :", male_radio.is_selected())
    click(driver, male_label)
    print("Radio 'Male' selected AFTER click      :", male_radio.is_selected())

    driver.save_screenshot(str(SHOTS / "example-02-output.png"))
    print("Screenshot saved: example-02-output.png")
finally:
    driver.quit()
