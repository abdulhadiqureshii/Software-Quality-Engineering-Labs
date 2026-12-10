"""
Lab 02 - Task 01: Environment & Bug-Hunting Setup
Course : Software Testing & QA / Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : STQA_Lab_Manual_02.pdf - Section 6, Task 1, page 6

Manual steps:
  1. Open https://www.saucedemo.com/ and log in as problem_user / secret_sauce.
  2. Confirm the Products page loads.
  3. Create or open your LAB02_<YourRollNumber> folder for today's work.
  4. Capture a screenshot of the Products page clearly showing the image issue.

Step 3: this repository's Lab-02 folder is the LAB02_CSC-23F-115 work folder.
The script also logs in as standard_user first, so the two Products pages
can be compared side by side.
"""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)
URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"   # public practice password printed in the lab manual


def products_page(driver, user):
    driver.get(URL)
    wait = WebDriverWait(driver, 15)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(user)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))
    title = driver.find_element(By.CLASS_NAME, "title").text
    items = driver.find_elements(By.CLASS_NAME, "inventory_item")
    images = [i.find_element(By.TAG_NAME, "img").get_attribute("src").rsplit("/", 1)[-1] for i in items]
    names = [i.find_element(By.CLASS_NAME, "inventory_item_name").text for i in items]
    return title, names, images


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    distinct = {}
    for user in ["standard_user", "problem_user"]:
        title, names, images = products_page(driver, user)
        distinct[user] = (len(set(images)), len(images), title)
        print(f"=== Logged in as {user} ===")
        print("Page heading :", title, "| URL:", driver.current_url)
        for name, img in zip(names, images):
            print(f"   {name:<36} image file: {img}")
        print(f"   Different image files on the page: {len(set(images))} of {len(images)}")
        driver.save_screenshot(str(SHOTS / f"task-01-products-{user}.png"))
        print(f"Screenshot saved: task-01-products-{user}.png")
        driver.delete_all_cookies()
    print()
    p_distinct, p_total, p_title = distinct["problem_user"]
    s_distinct, s_total, _ = distinct["standard_user"]
    print("Products page loaded for problem_user:", "YES" if p_title == "Products" else "NO")
    print(f"standard_user: {s_distinct} different images for {s_total} products")
    print(f"problem_user : {p_distinct} different image(s) for {p_total} products")
    if p_distinct < s_distinct:
        print("Image issue CONFIRMED: problem_user does not show each product's own image.")
    else:
        print("Image issue NOT seen in this run.")
finally:
    driver.quit()
