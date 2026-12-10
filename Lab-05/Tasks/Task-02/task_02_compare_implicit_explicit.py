"""
Lab 05 - Task 02: Compare implicit wait vs explicit wait
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_05_Waiting_Mechanisms_Basic_Hassan_Raza.pdf - Lab Task 2, page 3

"Compare the behavior of implicit wait vs explicit wait by timing how long
each takes to locate an element."

Fair comparison:
  * Same element: the "Visible After 5 Seconds" button (id visibleAfter),
    which is added to the page about 5 seconds after it loads.
  * Same timeout: 15 seconds for both.
  * Fresh browser for each trial, so neither benefits from the other.
  * The timer starts right after driver.get() returns and stops when the
    element is found - only the waiting time is measured.
  * Each method is run 3 times and the average is reported.
"""

from pathlib import Path
import statistics
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

URL = "https://demoqa.com/dynamic-properties"
TIMEOUT = 15
ROUNDS = 3


def implicit_trial(take_screenshot=False):
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(TIMEOUT)
        driver.get(URL)
        start = time.perf_counter()
        driver.find_element(By.ID, "visibleAfter")
        elapsed = time.perf_counter() - start
        if take_screenshot:
            driver.save_screenshot(str(SHOTS / "task-02-implicit-found.png"))
        return elapsed
    finally:
        driver.quit()


def explicit_trial(take_screenshot=False):
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        start = time.perf_counter()
        WebDriverWait(driver, TIMEOUT).until(
            EC.presence_of_element_located((By.ID, "visibleAfter")))
        elapsed = time.perf_counter() - start
        if take_screenshot:
            driver.save_screenshot(str(SHOTS / "task-02-explicit-found.png"))
        return elapsed
    finally:
        driver.quit()


implicit_times, explicit_times = [], []
for n in range(1, ROUNDS + 1):
    t_imp = implicit_trial(take_screenshot=(n == 1))
    t_exp = explicit_trial(take_screenshot=(n == 1))
    implicit_times.append(t_imp)
    explicit_times.append(t_exp)
    print(f"Round {n}:  implicit = {t_imp:.3f} s   explicit = {t_exp:.3f} s")

print()
print(f"Average implicit wait : {statistics.mean(implicit_times):.3f} s")
print(f"Average explicit wait : {statistics.mean(explicit_times):.3f} s")
diff = statistics.mean(implicit_times) - statistics.mean(explicit_times)
print(f"Difference            : {abs(diff):.3f} s "
      f"({'explicit' if diff > 0 else 'implicit'} was faster on average)")
print()
print("Observation: both methods waited for the SAME delayed element, so both")
print("took roughly the time the page needs to add it. The difference is in")
print("behaviour, not speed: the implicit wait applies to every find_element()")
print("call for the whole session, while the explicit wait waits for one")
print("specific condition (presence, visibility, clickability...) only where it")
print("is written, which makes it more precise and easier to control.")
print("Screenshots saved: task-02-implicit-found.png, task-02-explicit-found.png")
