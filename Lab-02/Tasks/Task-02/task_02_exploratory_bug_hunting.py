"""
Lab 02 - Task 02: Exploratory Bug Hunting
Course : Software Testing & QA / Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : STQA_Lab_Manual_02.pdf - Section 6, Task 2, page 6

Manual steps:
  1. Explore problem_user across the Products page, Cart, and Checkout flow -
     note every inconsistency you see, in plain language.
  2. Log in as performance_glitch_user and observe how long the Products page
     takes to load compared to standard_user.
  3. Under problem_user, try sorting products by name and by price - does the
     sort order behave correctly?
  4. Under problem_user, try adding a product to the cart - does the cart
     badge count update correctly?
  5. Write down every observation before you formalize anything.

Every check below is done the same way on standard_user (the baseline) and
problem_user, and every observation is written from what the page actually
showed. Results: Output/results/task-02-observations.csv (+ console),
evidence: Output/screenshots/task-02-*.png
"""

import csv
from pathlib import Path
import time

from selenium import webdriver
from selenium.common.exceptions import (ElementClickInterceptedException,
                                        NoSuchElementException, TimeoutException)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

LAB = Path(__file__).resolve().parents[2]
SHOTS = LAB / "Output" / "screenshots"
RESULTS = LAB / "Output" / "results"
SHOTS.mkdir(parents=True, exist_ok=True)
RESULTS.mkdir(parents=True, exist_ok=True)

URL = "https://www.saucedemo.com/"
PASSWORD = "secret_sauce"      # public practice password printed in the lab manual

observations = []


def note(account, area, action, actual, evidence=""):
    obs_id = f"OBS_{len(observations) + 1:02d}"
    observations.append([obs_id, account, area, action, actual, evidence])
    print(f"{obs_id} [{account} | {area}] {action}")
    print(f"       -> {actual}" + (f"   (evidence: {evidence})" if evidence else ""))


def shot(driver, name):
    driver.save_screenshot(str(SHOTS / name))
    return name


driver = None


def login(user):
    """Open a NEW clean browser session and log in.

    Found while testing: after two logins in the same browser session,
    SauceDemo silently ignores further Login clicks (no error, page stays
    on the login form). A fresh session per login avoids that.
    """
    global driver
    if driver is not None:
        driver.quit()
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get(URL)
    wait = WebDriverWait(driver, 30)
    wait.until(EC.visibility_of_element_located((By.ID, "user-name"))).send_keys(user)
    driver.find_element(By.ID, "password").send_keys(PASSWORD)
    start = time.perf_counter()
    driver.find_element(By.ID, "login-button").click()
    wait.until(EC.visibility_of_element_located((By.CLASS_NAME, "inventory_list")))
    return time.perf_counter() - start


def product_list(driver):
    items = driver.find_elements(By.CLASS_NAME, "inventory_item")
    out = []
    for it in items:
        price = it.find_element(By.CLASS_NAME, "inventory_item_price").text
        out.append({
            "name": it.find_element(By.CLASS_NAME, "inventory_item_name").text,
            "price": float(price.replace("$", "")),
            "image": it.find_element(By.TAG_NAME, "img").get_attribute("src").rsplit("/", 1)[-1],
        })
    return out


def badge(driver):
    found = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
    return int(found[0].text) if found else 0


def click(driver, element):
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    try:
        element.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", element)


def sort_check(driver, user, label, key, reverse):
    Select(driver.find_element(By.CLASS_NAME, "product_sort_container")).select_by_visible_text(label)
    time.sleep(0.5)
    try:  # some broken accounts answer sorting with a JS alert
        alert = driver.switch_to.alert
        text = alert.text
        alert.accept()
        return f"a pop-up appeared: '{text}'", False
    except Exception:
        pass
    items = product_list(driver)
    values = [i[key] for i in items]
    correct = values == sorted(values, reverse=reverse)
    first_three = ", ".join(str(v) for v in values[:3])
    return f"order shown starts: {first_three} ... -> {'CORRECTLY' if correct else 'NOT'} sorted", correct


def add_all_to_cart(driver):
    rows = []
    for it in driver.find_elements(By.CLASS_NAME, "inventory_item"):
        name = it.find_element(By.CLASS_NAME, "inventory_item_name").text
        button = it.find_element(By.CSS_SELECTOR, "button.btn_inventory")
        before_badge, before_text = badge(driver), button.text
        click(driver, button)
        time.sleep(0.3)
        after_text = it.find_element(By.CSS_SELECTOR, "button.btn_inventory").text
        rows.append((name, before_text, after_text, before_badge, badge(driver)))
    return rows


try:
    # ---- Step 2: load time, performance_glitch_user vs standard_user ----------
    times = {}
    for user in ["standard_user", "performance_glitch_user", "standard_user", "performance_glitch_user"]:
        times.setdefault(user, []).append(login(user))
    for user, t in times.items():
        print(f"Login -> Products page, {user}: " + ", ".join(f"{x:.2f}s" for x in t))
    std, glitch = sum(times["standard_user"]) / 2, sum(times["performance_glitch_user"]) / 2
    note("performance_glitch_user", "Login / Products",
         "Timed Login click until the product list was visible (2 runs each)",
         f"average {glitch:.2f}s vs {std:.2f}s for standard_user "
         f"({glitch / std:.1f}x slower)", shot(driver, "task-02-performance-glitch-products.png"))

    # ---- Baseline + problem_user Products page ---------------------------------
    login("standard_user")
    baseline = product_list(driver)
    login("problem_user")
    problem = product_list(driver)
    same_image = len({p["image"] for p in problem}) < len({b["image"] for b in baseline})
    note("problem_user", "Products page",
         "Compared each product's image with standard_user",
         f"{len({p['image'] for p in problem})} distinct image file(s) for {len(problem)} products "
         f"(standard_user: {len({b['image'] for b in baseline})}); image file shown: "
         f"{sorted({p['image'] for p in problem})}" if same_image else "images match standard_user",
         shot(driver, "task-02-problem-user-images.png"))

    # ---- Step 3: sorting --------------------------------------------------------
    for user in ["standard_user", "problem_user"]:
        login(user)
        for label, key, rev in [("Name (Z to A)", "name", True), ("Price (low to high)", "price", False),
                                ("Price (high to low)", "price", True)]:
            result, ok = sort_check(driver, user, label, key, rev)
            if user == "problem_user" or not ok:
                note(user, "Sorting", f"Chose sort '{label}'", result,
                     shot(driver, f"task-02-sort-{user}-{label.split()[0].lower()}-{'za' if 'Z' in label else ('low' if 'low to' in label else 'high')}.png"))
            else:
                print(f"   baseline {user} '{label}': {result}")

    # ---- Step 4: add to cart / badge -------------------------------------------
    for user in ["standard_user", "problem_user"]:
        login(user)
        rows = add_all_to_cart(driver)
        broken = [r for r in rows if r[4] != r[3] + 1]
        print(f"   {user} Add-to-cart, per product (name, button before->after, badge before->after):")
        for r in rows:
            print(f"      {r[0]:<36} '{r[1]}' -> '{r[2]}'   badge {r[3]} -> {r[4]}")
        if user == "problem_user" or broken:
            note(user, "Cart badge",
                 "Clicked 'Add to cart' on all 6 products one by one",
                 f"badge went up for {len(rows) - len(broken)} of {len(rows)} products; "
                 f"did NOT go up for: {', '.join(r[0] for r in broken) or 'none'}; final badge = {badge(driver)}",
                 shot(driver, f"task-02-add-to-cart-{user}.png"))

        # Remove from the Products page
        removable = [b for b in driver.find_elements(By.CSS_SELECTOR, "button.btn_inventory")
                     if b.text.lower() == "remove"]
        if removable and user == "problem_user":
            before = badge(driver)
            click(driver, removable[0])
            time.sleep(0.3)
            note(user, "Cart badge", "Clicked 'Remove' on the first product showing Remove",
                 f"badge {before} -> {badge(driver)}"
                 + (" (did NOT go down)" if badge(driver) >= before else " (went down)"),
                 shot(driver, "task-02-remove-problem-user.png"))

    # ---- Product details page ---------------------------------------------------
    for user in ["standard_user", "problem_user"]:
        login(user)
        first = driver.find_elements(By.CLASS_NAME, "inventory_item_name")[0]
        clicked = first.text
        click(driver, first)
        try:
            WebDriverWait(driver, 10).until(EC.visibility_of_element_located(
                (By.CLASS_NAME, "inventory_details_name")))
            shown = driver.find_element(By.CLASS_NAME, "inventory_details_name").text
            res = f"clicked '{clicked}', details page shows '{shown}'" + \
                  (" (MISMATCH)" if shown != clicked else " (correct)")
        except TimeoutException:
            res = f"clicked '{clicked}', details page did not open; URL {driver.current_url}"
        if user == "problem_user" or "MISMATCH" in res:
            note(user, "Product details", "Clicked the first product's name", res,
                 shot(driver, f"task-02-details-{user}.png"))

    # ---- Checkout form ----------------------------------------------------------
    for user in ["standard_user", "problem_user"]:
        login(user)
        click(driver, driver.find_elements(By.CSS_SELECTOR, "button.btn_inventory")[0])
        click(driver, driver.find_element(By.CLASS_NAME, "shopping_cart_link"))
        WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.ID, "checkout")))
        click(driver, driver.find_element(By.ID, "checkout"))
        WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "first-name")))
        typed = {"first-name": "Abdul", "last-name": "Qureshi", "postal-code": "75500"}
        for fid, val in typed.items():
            driver.find_element(By.ID, fid).send_keys(val)
            time.sleep(0.2)
        actual = {fid: driver.find_element(By.ID, fid).get_attribute("value") for fid in typed}
        mismatch = {k: v for k, v in actual.items() if v != typed[k]}
        form_shot = shot(driver, f"task-02-checkout-form-{user}.png")
        if user == "problem_user" or mismatch:
            note(user, "Checkout - Your Information",
                 "Typed First='Abdul', Last='Qureshi', Zip='75500'",
                 f"fields now contain {actual}" + (f" -> WRONG: {mismatch}" if mismatch else " (all correct)"),
                 form_shot)
        click(driver, driver.find_element(By.ID, "continue"))
        time.sleep(1)
        errors = driver.find_elements(By.CSS_SELECTOR, "h3[data-test='error']")
        if errors:
            outcome = f"stayed on the form with error: '{errors[0].text}'"
        else:
            outcome = f"moved to '{driver.find_element(By.CLASS_NAME, 'title').text}' ({driver.current_url})"
            try:
                click(driver, driver.find_element(By.ID, "finish"))
                time.sleep(1)
                done = driver.find_elements(By.CLASS_NAME, "complete-header")
                outcome += "; after Finish: " + (done[0].text if done else f"no confirmation, URL {driver.current_url}")
            except NoSuchElementException:
                outcome += "; Finish button not found"
        if user == "problem_user" or errors:
            note(user, "Checkout - Continue", "Clicked Continue on the checkout form", outcome,
                 shot(driver, f"task-02-checkout-continue-{user}.png"))
        else:
            print(f"   baseline {user} checkout: {outcome}")

finally:
    if driver is not None:
        driver.quit()

out = RESULTS / "task-02-observations.csv"
with out.open("w", newline="", encoding="utf-8") as fh:
    writer = csv.writer(fh)
    writer.writerow(["Observation ID", "Account", "Area", "What I did", "What actually happened", "Evidence"])
    writer.writerows(observations)
print()
print(f"{len(observations)} observations written to {out.name}")
