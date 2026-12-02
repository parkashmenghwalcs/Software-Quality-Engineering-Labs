from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

# Exercise 6: Dropdown Selection
# Selenium's official web form contains a standard HTML select named "my-select".

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://www.selenium.dev/selenium/web/web-form.html")
    driver.maximize_window()

    dropdown_element = wait.until(
        EC.presence_of_element_located((By.NAME, "my-select"))
    )
    dropdown = Select(dropdown_element)

    # 1. Select by visible text.
    dropdown.select_by_visible_text("Two")
    print("Selected by visible text:", dropdown.first_selected_option.text)

    # 2. Select by zero-based index (2 means the third option).
    dropdown.select_by_index(2)
    print("Selected by index 2:", dropdown.first_selected_option.text)

    # 3. Select by option value.
    dropdown.select_by_value("1")
    print("Selected by value '1':", dropdown.first_selected_option.text)

    assert dropdown.first_selected_option.get_attribute("value") == "1"

    print("Verification: Dropdown selections were performed and checked.")
    print("STATUS: PASSED")

except Exception as error:
    print("STATUS: FAILED")
    print("Error:", error)
    raise
finally:
    time.sleep(2)
    driver.quit()
