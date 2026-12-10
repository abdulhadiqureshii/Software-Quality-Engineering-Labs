"""
Lab 07 - Task 03  (manual: Lab Task 21)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_07_Form_Validation_Hassan_Raza.pdf - Lab Tasks, page 2

"Test the password confirmation field - enter mismatched passwords and
verify the error."

Note on the website: the DemoQA practice form used in the other Lab 07
tasks has NO password or confirm-password field. This task therefore uses
the public automation-practice register page
https://practice.expandtesting.com/register, which has
Username, Password and Confirm Password fields.

Only mismatched passwords are submitted, so no account is created.
"""

from pathlib import Path

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

URL = "https://practice.expandtesting.com/register"

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get(URL)
    wait = WebDriverWait(driver, 15)

    wait.until(EC.visibility_of_element_located((By.ID, "username"))).send_keys("abdulhadi115")
    driver.find_element(By.ID, "password").send_keys("Lab07Pass!")
    driver.find_element(By.ID, "confirmPassword").send_keys("Different99")
    print("Username         : abdulhadi115")
    print("Password         : Lab07Pass!")
    print("Confirm Password : Different99   (deliberately different)")

    button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
    try:
        button.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", button)

    # The site shows its message in a flash box with id="flash"
    flash = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    message = flash.text.replace("\n", " ").replace("×", "").strip()
    print()
    print("Error shown on page:", message)
    print("Current URL        :", driver.current_url)

    still_on_register = driver.current_url.rstrip("/").endswith("/register")
    mentions_match = "match" in message.lower()
    print("Stayed on the register page (not registered):", still_on_register)
    print("Error mentions the passwords not matching  :", mentions_match)

    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", flash)
    driver.save_screenshot(str(SHOTS / "task-03-output.png"))
    print("Screenshot saved: task-03-output.png")

    verdict = "PASS" if (still_on_register and mentions_match) else "FAIL"
    print("RESULT:", verdict)
    assert verdict == "PASS"
finally:
    driver.quit()
