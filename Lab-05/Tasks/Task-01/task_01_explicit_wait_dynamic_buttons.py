"""
Lab 05 - Task 01: Explicit waits for every dynamic button
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf - Lab Task 1, page 3

"Navigate to demoqa.com/dynamic-properties and use explicit wait to interact
with each dynamically enabled button."

The page has three buttons that change about 5 seconds after loading:
  * "Will enable 5 seconds"  (id enableAfter)  - disabled  -> enabled
  * "Color Change"           (id colorChange)  - gets the red 'text-danger' class
  * "Visible After 5 Seconds"(id visibleAfter) - hidden    -> visible
Each one gets its own explicit-wait condition, then it is clicked.
No implicit wait is used.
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
    """The site's fixed footer can cover a button, so fall back to a JS click."""
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
        return "normal click"
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)
        return "JS click (footer covered the button)"


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/dynamic-properties")
    start = time.perf_counter()
    wait = WebDriverWait(driver, 15)

    # Before the waits: record the starting state of each button
    enable_btn = driver.find_element(By.ID, "enableAfter")
    color_btn = driver.find_element(By.ID, "colorChange")
    print("At page load : 'enableAfter' enabled =", enable_btn.is_enabled(),
          "| 'colorChange' class =", color_btn.get_attribute("class"),
          "| 'visibleAfter' on page =", bool(driver.find_elements(By.ID, "visibleAfter")))
    driver.save_screenshot(str(SHOTS / "task-01-before-waits.png"))

    # 1. Wait until the button becomes clickable (enabled)
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    print(f"[{time.perf_counter() - start:4.1f}s] 'enableAfter' is now clickable -> clicked with",
          click(driver, btn))

    # 2. Wait until the colour-change button gets its new CSS class
    wait.until(lambda d: "text-danger" in d.find_element(By.ID, "colorChange").get_attribute("class"))
    color_btn = driver.find_element(By.ID, "colorChange")
    print(f"[{time.perf_counter() - start:4.1f}s] 'colorChange' changed colour: "
          f"{color_btn.value_of_css_property('color')} -> clicked with", click(driver, color_btn))

    # 3. Wait until the hidden button becomes visible
    visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    print(f"[{time.perf_counter() - start:4.1f}s] 'visibleAfter' is now visible: "
          f"'{visible_btn.text}' -> clicked with", click(driver, visible_btn))

    driver.save_screenshot(str(SHOTS / "task-01-output.png"))
    print("RESULT: PASS - all three dynamic buttons were waited for and clicked.")
    print("Screenshots saved: task-01-before-waits.png, task-01-output.png")
finally:
    driver.quit()
