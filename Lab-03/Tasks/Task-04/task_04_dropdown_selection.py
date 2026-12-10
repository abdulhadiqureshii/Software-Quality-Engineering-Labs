"""
Lab 03 - Task 04  (manual: Exercise 6 - Dropdown Selection)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_03_Interacting_with_Form_Elements.pdf - Exercise 6, page 4

"Locate a standard HTML select dropdown. Select options by visible text,
index, and value, and print the selected option after each action. The
option text and value must exist in the current dropdown HTML."

Page used: https://demoqa.com/select-menu  ->  <select id="oldSelectMenu">
The options are read from the live page first, so the script uses only
text and values that really exist.
"""

from pathlib import Path

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/select-menu")

    element = driver.find_element(By.ID, "oldSelectMenu")
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
    dropdown = Select(element)

    options = [(i, o.text, o.get_attribute("value")) for i, o in enumerate(dropdown.options)]
    print("Options in the dropdown (index, text, value):")
    for item in options:
        print("  ", item)
    print("Initially selected:", dropdown.first_selected_option.text)

    dropdown.select_by_visible_text("Purple")
    print("select_by_visible_text('Purple') ->", dropdown.first_selected_option.text)
    by_text = dropdown.first_selected_option.text == "Purple"

    dropdown.select_by_index(2)
    print("select_by_index(2)               ->", dropdown.first_selected_option.text,
          "(expected:", options[2][1] + ")")
    by_index = dropdown.first_selected_option.text == options[2][1]

    dropdown.select_by_value("6")
    expected_text = next(text for _, text, value in options if value == "6")
    print("select_by_value('6')             ->", dropdown.first_selected_option.text,
          "(expected:", expected_text + ")")
    by_value = dropdown.first_selected_option.text == expected_text

    driver.save_screenshot(str(SHOTS / "task-04-output.png"))
    passed = by_text and by_index and by_value
    print("RESULT:", "PASS - all three selection methods worked" if passed else "FAIL")
    print("Screenshot saved: task-04-output.png")
    assert passed
finally:
    driver.quit()
