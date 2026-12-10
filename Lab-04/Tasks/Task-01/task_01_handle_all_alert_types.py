"""
Lab 04 - Task 01: Handle all three alert types
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_04_Handling_Alerts_and_Popups_Hassan_Raza.pdf - Lab Task 1, page 3

"Visit demoqa.com/alerts and handle all three alert types: simple alert,
confirm, and prompt."

One browser session handles:
  1. the simple alert       -> accept()
  2. the confirm dialog     -> accept() (OK)
  3. the prompt dialog      -> send_keys() + accept()
and checks the page's response after the confirm and the prompt.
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


def open_dialog(driver, wait, button_id):
    click(driver, wait.until(EC.presence_of_element_located((By.ID, button_id))))
    wait.until(EC.alert_is_present())
    return driver.switch_to.alert


driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")
    wait = WebDriverWait(driver, 10)

    # 1. Simple alert
    alert = open_dialog(driver, wait, "alertButton")
    print("[1] Simple alert text :", alert.text)
    alert.accept()
    print("[1] Simple alert accepted (OK).")

    # 2. Confirm dialog - press OK this time
    confirm = open_dialog(driver, wait, "confirmButton")
    print("[2] Confirm text      :", confirm.text)
    confirm.accept()
    confirm_result = wait.until(EC.visibility_of_element_located((By.ID, "confirmResult"))).text
    print("[2] Page result       :", confirm_result)
    assert "Ok" in confirm_result, "Expected the page to report that OK was selected"

    # 3. Prompt dialog
    prompt = open_dialog(driver, wait, "promtButton")
    print("[3] Prompt message    :", prompt.text)
    prompt.send_keys("Selenium Lab 04")
    prompt.accept()
    prompt_result = wait.until(EC.visibility_of_element_located((By.ID, "promptResult"))).text
    print("[3] Prompt response   :", prompt_result)
    assert "Selenium Lab 04" in prompt_result, "Typed prompt text not shown on the page"

    driver.execute_script("window.scrollTo(0, 250);")
    driver.save_screenshot(str(SHOTS / "task-01-output.png"))
    print("RESULT: all three dialog types handled successfully.")
    print("Screenshot saved: task-01-output.png")
finally:
    driver.quit()
