"""
SQE Lab 08 - Task 1: Capture screenshots of three different websites.
Student: Parkash Menghwal
"""
from pathlib import Path
from time import sleep
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

OUTPUT_DIR = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

WEBSITES = [
    ("wikipedia", "https://www.wikipedia.org"),
    ("python", "https://www.python.org"),
    ("example", "https://example.com"),
]

driver = webdriver.Chrome()
try:
    driver.maximize_window()
    for name, url in WEBSITES:
        print(f"\nOpening: {url}")
        driver.get(url)
        WebDriverWait(driver, 20).until(
            lambda browser: browser.execute_script("return document.readyState") == "complete"
        )
        sleep(1)  # Brief pause for visual rendering.
        screenshot_path = OUTPUT_DIR / f"{name}_screenshot.png"
        saved = driver.save_screenshot(str(screenshot_path))
        if not saved:
            raise RuntimeError(f"Screenshot could not be saved: {screenshot_path}")
        print(f"Screenshot saved: {screenshot_path}")
finally:
    driver.quit()

print("\nTask 1 completed: screenshots captured for all three websites.")
