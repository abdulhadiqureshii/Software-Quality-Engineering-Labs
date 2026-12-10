"""
Lab 02 - Exercise 01 (Section 7, step 3): Retest of BUG_006
Course : Software Testing & QA / Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : STQA_Lab_Manual_02.pdf - Section 7 "Defect Logging and Life Cycle Simulation", page 7

In the life-cycle simulation the developer marks BUG_006 as "Fixed". As the
tester I now RETEST it by repeating the exact steps from the bug report on
the live site:
  1. Log in as problem_user.  2. Add one item, open the cart, click Checkout.
  3. Type First Name "Abdul", Last Name "Qureshi", Postal Code "75500".
  4. Click Continue.
If the three fields keep their values and Checkout: Overview opens, the bug
moves to CLOSED; otherwise it moves to REOPENED.
"""

from pathlib import Path
import time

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
    driver.maximize_window()
    wait = WebDriverWait(driver, 20)
    driver.get("https://www.saucedemo.com/")
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("problem_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))

    click(driver, driver.find_elements(By.CSS_SELECTOR, "button.btn_inventory")[0])
    click(driver, driver.find_element(By.CLASS_NAME, "shopping_cart_link"))
    click(driver, wait.until(EC.element_to_be_clickable((By.ID, "checkout"))))
    wait.until(EC.visibility_of_element_located((By.ID, "first-name")))

    typed = {"first-name": "Abdul", "last-name": "Qureshi", "postal-code": "75500"}
    for field_id, value in typed.items():
        driver.find_element(By.ID, field_id).send_keys(value)
        time.sleep(0.2)
    actual = {f: driver.find_element(By.ID, f).get_attribute("value") for f in typed}
    print("Typed               :", typed)
    print("Fields now contain  :", actual)
    driver.save_screenshot(str(SHOTS / "exercise-01-retest-bug-006-form.png"))

    click(driver, driver.find_element(By.ID, "continue"))
    time.sleep(1)
    errors = driver.find_elements(By.CSS_SELECTOR, "h3[data-test='error']")
    print("After Continue      :", f"error '{errors[0].text}'" if errors else driver.current_url)
    driver.save_screenshot(str(SHOTS / "exercise-01-retest-bug-006-continue.png"))

    fixed = actual == typed and not errors and "checkout-step-two" in driver.current_url
    print()
    print("RETEST RESULT for BUG_006:", "PASS -> status CLOSED" if fixed
          else "FAIL (same behaviour as reported) -> status REOPENED")
    print("Screenshots saved: exercise-01-retest-bug-006-form.png, exercise-01-retest-bug-006-continue.png")
finally:
    driver.quit()
