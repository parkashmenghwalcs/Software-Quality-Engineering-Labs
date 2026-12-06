"""
SQE Lab 08 - Task 3: Save a timestamped screenshot whenever a unittest fails.
Student: Parkash Menghwal
"""
from datetime import datetime
from pathlib import Path
import unittest

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

OUTPUT_DIR = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


class TimestampedFailureScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def test_page_title(self):
        self.driver.get("https://www.wikipedia.org")
        WebDriverWait(self.driver, 20).until(
            lambda browser: browser.execute_script("return document.readyState") == "complete"
        )

        # This assertion should pass when the Wikipedia page loads correctly.
        self.assertIn("Wikipedia", self.driver.title)

    def tearDown(self):
        # unittest records failed assertions in result.failures and raised errors
        # in result.errors. Save evidence only when this test has failed.
        outcome = getattr(self, "_outcome", None)
        result = getattr(outcome, "result", None)
        failed = False

        if result is not None:
            failed = any(test is self for test, _ in result.failures)
            failed = failed or any(test is self for test, _ in result.errors)

        if failed and getattr(self, "driver", None) is not None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_path = OUTPUT_DIR / f"failure_{timestamp}.png"
            try:
                saved = self.driver.save_screenshot(str(screenshot_path))
                if saved:
                    print(f"\nFailure screenshot saved: {screenshot_path}")
                else:
                    print(f"\nCould not save failure screenshot: {screenshot_path}")
            except Exception as exc:
                print(f"\nScreenshot capture error: {exc}")

        if getattr(self, "driver", None) is not None:
            self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
