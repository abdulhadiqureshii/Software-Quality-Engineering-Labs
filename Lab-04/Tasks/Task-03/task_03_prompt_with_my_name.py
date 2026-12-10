"""
Lab 04 - Task 03: Enter my name in a prompt and verify the response
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf - Lab Task 3, page 3

"Handle a prompt dialog by entering your name and verifying it appears in
the response text."
"""

from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

MY_NAME = "Abdul Hadi Qureshi"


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

    click(driver, wait.until(EC.presence_of_element_located((By.ID, "promtButton"))))
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message :", prompt.text)
    prompt.send_keys(MY_NAME)
    prompt.accept()
    print("Name entered   :", MY_NAME)

    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Response text  :", result.text)

    found = MY_NAME in result.text
    print("Name appears in the response:", "YES - PASS" if found else "NO - FAIL")
    assert found, "My name was not shown in the prompt response"

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", result)
    driver.save_screenshot(str(SHOTS / "task-03-output.png"))
    print("Screenshot saved: task-03-output.png")
finally:
    driver.quit()
