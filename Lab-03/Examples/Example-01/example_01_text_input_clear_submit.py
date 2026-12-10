"""
Lab 03 - Example 1: Text Input, Clear, and Submit
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_03_Interacting_with_Form_Elements.pdf - Example 1, page 3

Open a search page, find the search field, type a query, clear it, type a
second query, press Enter, and print the results page title.

Note: the manual uses Google. When Google detects an automated browser it
can answer with its "unusual traffic" check page (URL /sorry/) instead of
results. The script detects that, says so in the output, and repeats the
exact same steps on DuckDuckGo, whose search field is also named "q".
"""

from pathlib import Path
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

SITES = [("Google", "https://www.google.com"), ("DuckDuckGo", "https://duckduckgo.com")]


def search_steps(driver, name, url):
    print(f"--- {name} ---")
    driver.get(url)
    search = driver.find_element(By.NAME, "q")
    search.send_keys("Selenium WebDriver tutorial")
    print("Typed       :", search.get_attribute("value"))
    time.sleep(1)
    search.clear()
    print("After clear :", repr(search.get_attribute("value")))
    search.send_keys("Software Quality Engineering")
    print("Typed again :", search.get_attribute("value"))
    search.send_keys(Keys.RETURN)
    time.sleep(3)


driver = webdriver.Chrome()
try:
    for name, url in SITES:
        search_steps(driver, name, url)
        if "/sorry/" in driver.current_url:
            driver.save_screenshot(str(SHOTS / "example-01-google-blocked.png"))
            print("Google showed its 'unusual traffic' check page to the automated")
            print("browser (screenshot: example-01-google-blocked.png), so no results")
            print("page was returned. Repeating the same steps on the next site.")
            continue
        print("Results page title:", driver.title)
        print("Results page URL  :", driver.current_url)
        driver.save_screenshot(str(SHOTS / "example-01-output.png"))
        print("Screenshot saved: example-01-output.png")
        break
finally:
    driver.quit()
