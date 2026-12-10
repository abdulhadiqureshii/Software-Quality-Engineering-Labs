"""
Lab 06 - Task 03: Timestamped screenshot on every test failure
Course : Software Quality Engineering (Lab Instructor: Hassan Raza)
Student: Abdul Hadi Qureshi | Reg. No: CSC-23F-115
Source : SQE_Lab_06_Taking_Screenshots_Hassan_Raza.pdf - Lab Task 3, page 3

"Create a test that automatically saves a timestamped screenshot on every
test failure."

How it works:
  * Every test class inherits from ScreenshotOnFailureTestCase.
  * In tearDown() it checks whether the test that just ran failed or raised
    an error. If so, it saves  task-03-FAIL-<test name>-<YYYYmmdd_HHMMSS>.png
    automatically - no try/except is needed inside the tests.

To prove the mechanism works, the suite contains:
  * 2 tests that should PASS (no screenshot is taken), and
  * 1 test that FAILS ON PURPOSE (it expects a wrong title) so that the
    automatic failure screenshot can be seen.
The run therefore ends with "FAILED (failures=1)" - that is the expected
demonstration, not a broken script.
"""

from datetime import datetime
from pathlib import Path
import unittest

from selenium import webdriver
from selenium.webdriver.common.by import By

SHOTS = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
SHOTS.mkdir(parents=True, exist_ok=True)


class ScreenshotOnFailureTestCase(unittest.TestCase):
    """Base class: takes a timestamped screenshot whenever a test fails."""

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def _this_test_failed(self):
        # Python 3.11+: failures and errors are recorded on the result object
        # before tearDown() runs.
        result = self._outcome.result
        problems = list(result.failures) + list(result.errors)
        return any(test is self for test, _ in problems)

    def tearDown(self):
        try:
            if self._this_test_failed():
                stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                name = self._testMethodName
                path = SHOTS / f"task-03-FAIL-{name}-{stamp}.png"
                self.driver.save_screenshot(str(path))
                print(f"\n  >> {name} failed - screenshot saved: {path.name}")
        finally:
            self.driver.quit()


class PythonOrgTests(ScreenshotOnFailureTestCase):

    def test_1_title_contains_python(self):
        self.driver.get("https://www.python.org")
        self.assertIn("Python", self.driver.title)

    def test_2_search_box_is_present(self):
        self.driver.get("https://www.python.org")
        search = self.driver.find_element(By.ID, "id-search-field")
        self.assertTrue(search.is_displayed())

    def test_3_deliberate_failure_wrong_title(self):
        """Fails on purpose to demonstrate the automatic failure screenshot."""
        self.driver.get("https://www.python.org")
        self.assertEqual(self.driver.title, "This Title Does Not Exist")


if __name__ == "__main__":
    unittest.main(verbosity=2)
