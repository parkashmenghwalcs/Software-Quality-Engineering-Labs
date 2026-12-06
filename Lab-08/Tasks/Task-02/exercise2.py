"""
SQE Lab 08 - Task 2: Capture only a website header element.
Student: Parkash Menghwal
"""
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

OUTPUT_DIR = Path(__file__).resolve().parents[2] / "Output" / "screenshots"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / "wikipedia_header.png"

driver = webdriver.Chrome()
try:
    driver.get("https://www.wikipedia.org")
    driver.maximize_window()

    # Try common header selectors. The first matching visible element is used.
    selectors = ["header", "#www-wikipedia-org", ".central-textlogo"]
    header = None
    for selector in selectors:
        matches = driver.find_elements(By.CSS_SELECTOR, selector)
        for element in matches:
            if element.is_displayed():
                header = element
                print(f"Header located using CSS selector: {selector}")
                break
        if header is not None:
            break

    if header is None:
        raise RuntimeError(
            "Could not locate a visible header. Inspect the website DOM and update selectors."
        )

    WebDriverWait(driver, 15).until(lambda browser: header.is_displayed())
    if not header.screenshot(str(OUTPUT_FILE)):
        raise RuntimeError("Element screenshot was not saved.")
    print(f"Header element screenshot saved: {OUTPUT_FILE}")
finally:
    driver.quit()
