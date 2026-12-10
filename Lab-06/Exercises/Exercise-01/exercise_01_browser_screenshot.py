"""
Lab 06 - Exercise 1: Browser Screenshot
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf - Exercise 1, page 2

Opens Wikipedia, maximizes the window, waits briefly, saves a browser
screenshot, and also reads the screenshot as Base64 text and PNG bytes.
"""

from pathlib import Path
import time

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()
    time.sleep(2)

    # Save the current browser screenshot to a PNG file.
    path = SHOTS / "exercise-01-wikipedia_screenshot.png"
    driver.save_screenshot(str(path))
    print("Screenshot saved:", path.name)

    # Alternative screenshot representations:
    screenshot_b64 = driver.get_screenshot_as_base64()
    screenshot_bytes = driver.get_screenshot_as_png()
    print("Base64 characters:", len(screenshot_b64))
    print("PNG bytes:", len(screenshot_bytes))
finally:
    driver.quit()
