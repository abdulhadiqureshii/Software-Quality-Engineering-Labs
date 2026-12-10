"""
Lab 04 - Exercise 3: Prompt Dialog
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf - Exercise 3, page 3

Opens the prompt dialog, types the text used in the manual's example with
send_keys(), accepts it and prints the response shown on the page.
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

    click(driver, wait.until(EC.presence_of_element_located((By.ID, "promtButton"))))
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys("Hassan Raza")  # value used in the manual's example
    prompt.accept()

    result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult")))
    print("Prompt response:", result.text)

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", result)
    driver.save_screenshot(str(SHOTS / "exercise-03-output.png"))
    print("Screenshot saved: exercise-03-output.png")
finally:
    driver.quit()
