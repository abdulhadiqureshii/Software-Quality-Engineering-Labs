"""
Lab 06 - Task 02: Screenshot of only the header section of a website
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf - Lab Task 2, page 3

"Capture a screenshot only of the header section of any website."

Website: python.org. Its header element was found in DevTools as
<header class="main-header">. Only that element is captured with
element.screenshot(); a full-page screenshot is also saved for comparison.
"""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://www.python.org")

    header = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "header.main-header"))
    )
    header_path = SHOTS / "task-02-header-only.png"
    header.screenshot(str(header_path))
    print("Website       :", driver.title)
    print("Header found  : <header class='main-header'>")
    print("Header size   :", header.size["width"], "x", header.size["height"], "px")
    print("Header image  :", header_path.name)

    page_path = SHOTS / "task-02-full-page-for-comparison.png"
    driver.save_screenshot(str(page_path))
    print("Full page shot:", page_path.name)
finally:
    driver.quit()
