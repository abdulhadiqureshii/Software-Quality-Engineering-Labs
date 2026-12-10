"""
Lab 02 - Exercise 02: Challenge Exercise - Checkout Flow
Course : Software Testing & QA / Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : STQA_Lab_Manual_02.pdf - Section 10, pages 7-8

REQ-CHECKOUT-01: "A logged-in customer shall be able to complete checkout by
providing shipping information and confirming an order summary that matches
the items in their cart."

Logged in as standard_user, the checkout flow (Cart -> Checkout Info ->
Overview -> Finish) is deliberately pushed with the conditions the manual
lists. Each condition is executed on the live site and its actual result is
recorded. Results: Output/results/exercise-02-checkout-conditions.csv
"""

import csv
from pathlib import Path
import re
import time

from selenium import webdriver
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

LAB = Path(__file__).resolve().parents[2]
SHOTS = LAB / "Output" / "screenshots"
RESULTS = LAB / "Output" / "results"
SHOTS.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(parents=True, exist_ok=True)

URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"   # public practice password printed in the lab manual

rows = []
driver = None


def record(cid, condition, expected, actual, passed, evidence):
    status = "PASS" if passed else "FAIL"
    rows.append([cid, condition, expected, actual, status, evidence])
    print(f"{cid} {condition}")
    print(f"     expected: {expected}")
    print(f"     actual  : {actual}  ->  {status}  ({evidence})")


def shot(name):
    driver.save_screenshot(str(SHOTS / name))
    return name


def click(element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


def fresh_session_with_items(count):
    """New clean browser, log in, add `count` products, open the checkout form."""
    global driver
    if driver is not None:
        driver.quit()
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)
    wait = WebDriverWait(driver, 20)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))
    prices = []
    for item in driver.find_elements(By.CLASS_NAME, "inventory_item")[:count]:
        prices.append(float(item.find_element(By.CLASS_NAME, "inventory_item_price").text.strip("$")))
        click(item.find_element(By.CSS_SELECTOR, "button.btn_inventory"))
    click(driver.find_element(By.CLASS_NAME, "shopping_cart_link"))
    click(wait.until(EC.element_to_be_clickable((By.ID, "checkout"))))
    wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
    return prices


def fill(first, last, postal):
    for fid, val in (("first-name", first), ("last-name", last), ("postal-code", postal)):
        field = driver.find_element(By.ID, fid)
        field.clear()
        field.send_keys(val)
    click(driver.find_element(By.ID, "continue"))
    time.sleep(0.8)
    err = driver.find_elements(By.CSS_SELECTOR, "h3[data-test='error']")
    return err[0].text if err else None


def money(css):
    text = driver.find_element(By.CLASS_NAME, css).text
    return float(re.search(r"[\d.]+", text).group())


try:
    # C1-C3: each required field left blank
    for cid, blank, data in [("C1", "First Name", ("", "Qureshi", "75500")),
                             ("C2", "Last Name", ("Abdul", "", "75500")),
                             ("C3", "Postal Code", ("Abdul", "Qureshi", ""))]:
        fresh_session_with_items(1)
        error = fill(*data)
        record(cid, f"Leave {blank} blank and press Continue",
               f"Stay on the form with an error naming {blank}",
               f"error shown: '{error}'" if error else f"no error, moved to {driver.current_url}",
               bool(error) and blank in error, shot(f"exercise-02-{cid}-blank-{blank.split()[0].lower()}.png"))

    # C4: unusual characters / letters in the postal code
    fresh_session_with_items(1)
    error = fill("Abdul", "Qureshi", "ABC!@#$%")
    accepted = error is None and "checkout-step-two" in driver.current_url
    record("C4", "Postal code 'ABC!@#$%' (letters and symbols)",
           "Postal code rejected - it should contain only digits",
           "accepted, moved to Checkout: Overview" if accepted else f"rejected: '{error}'",
           not accepted, shot("exercise-02-C4-postal-symbols.png"))

    # C5: extremely long text in the name fields
    fresh_session_with_items(1)
    long_name = "A" * 300
    error = fill(long_name, long_name, "75500")
    accepted = error is None and "checkout-step-two" in driver.current_url
    record("C5", "300-character First and Last Name",
           "A sensible maximum length is enforced or the user is warned",
           "accepted all 300 characters, moved to Checkout: Overview" if accepted else f"rejected: '{error}'",
           not accepted, shot("exercise-02-C5-long-names.png"))

    # C6: total = sum of item prices (+ tax), multiple items
    prices = fresh_session_with_items(3)
    fill("Abdul", "Qureshi", "75500")
    item_total, tax, total = money("summary_subtotal_label"), money("summary_tax_label"), money("summary_total_label")
    expected_sum = round(sum(prices), 2)
    ok = abs(item_total - expected_sum) < 0.001 and abs(total - round(item_total + tax, 2)) < 0.001
    record("C6", f"3 items {prices}: check Item total and Total",
           f"Item total = {expected_sum:.2f} and Total = Item total + Tax",
           f"Item total {item_total:.2f}, Tax {tax:.2f} ({tax / item_total * 100:.2f}%), Total {total:.2f}",
           ok, shot("exercise-02-C6-overview-3-items.png"))

    # C7: browser Back from Overview to the info form - is the data kept?
    driver.back()
    WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "first-name")))
    kept = {f: driver.find_element(By.ID, f).get_attribute("value") for f in ("first-name", "last-name", "postal-code")}
    keeps = all(kept.values())
    record("C7", "On Overview press the browser Back button",
           "Return to Your Information with the typed details still filled in",
           f"returned to the form; field values now {kept}",
           keeps, shot("exercise-02-C7-back-button.png"))

    # C8: refresh on the Overview step - is the cart kept?
    fill("Abdul", "Qureshi", "75500")
    before = len(driver.find_elements(By.CLASS_NAME, "cart_item"))
    driver.refresh()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CLASS_NAME, "summary_info")))
    after = len(driver.find_elements(By.CLASS_NAME, "cart_item"))
    record("C8", "Refresh the page on Checkout: Overview",
           "The same items are still in the order summary",
           f"items before refresh: {before}, after refresh: {after}",
           before == after, shot("exercise-02-C8-refresh-overview.png"))

    # C9 + C10: finish with multiple items, then with one item
    for cid, count in (("C9", 3), ("C10", 1)):
        fresh_session_with_items(count)
        fill("Abdul", "Qureshi", "75500")
        click(driver.find_element(By.ID, "finish"))
        header = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.CLASS_NAME, "complete-header"))).text
        badge = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        record(cid, f"Complete checkout with {count} item(s)",
               "Order confirmation shown and the cart is emptied",
               f"header '{header}', cart badge {'gone' if not badge else badge[0].text}",
               "Thank you" in header and not badge, shot(f"exercise-02-{cid}-finish-{count}-items.png"))
finally:
    if driver is not None:
        driver.quit()

out = RESULTS / "exercise-02-checkout-conditions.csv"
with out.open("w", newline="", encoding="utf-8") as fh:
    writer = csv.writer(fh)
    writer.writerow(["Condition ID", "Test condition", "Expected", "Actual", "Status", "Evidence"])
    writer.writerows(rows)
passed = sum(1 for r in rows if r[4] == "PASS")
print()
print(f"{len(rows)} conditions executed: {passed} PASS, {len(rows) - passed} FAIL -> {out.name}")
