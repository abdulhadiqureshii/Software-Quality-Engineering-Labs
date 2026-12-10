"""
Lab 06 - Exercise 3: Screenshot on Test Failure (unittest)
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf - Exercise 3, page 3

The manual's unittest example: open Google and assert that "Google" is in
the title. A screenshot is saved only if the assertion fails. On the live
site the title is "Google", so this test is expected to PASS and therefore
no failure screenshot is created (Task 03 demonstrates a real failure).
"""

from pathlib import Path
import unittest

from selenium import webdriver

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        try:
            self.driver.get("https://www.google.com")
            print("\nPage title:", self.driver.title)
            assert "Google" in self.driver.title
        except AssertionError:
            path = SHOTS / "exercise-03-failure_screenshot.png"
            self.driver.save_screenshot(str(path))
            print("Assertion failed - screenshot saved:", path.name)
            raise

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
