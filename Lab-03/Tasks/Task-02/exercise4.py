from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Exercise 4: Checkbox State Verification
# Practice page contains two checkboxes; the first is initially unchecked.

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    driver.maximize_window()

    checkboxes = wait.until(
        EC.presence_of_all_elements_located((By.CSS_SELECTOR, "input[type='checkbox']"))
    )
    checkbox = checkboxes[0]

    initial_state = checkbox.is_selected()
    print("Initial checkbox state:", initial_state)

    checkbox.click()
    after_first_click = checkbox.is_selected()
    print("State after first click:", after_first_click)
    assert after_first_click != initial_state, "Checkbox did not change state."

    checkbox.click()
    after_second_click = checkbox.is_selected()
    print("State after second click:", after_second_click)
    assert after_second_click == initial_state, "Checkbox did not return to its original state."

    print("Verification: Checkbox changed state and returned to its original state.")
    print("STATUS: PASSED")

except Exception as error:
    print("STATUS: FAILED")
    print("Error:", error)
    raise
finally:
    time.sleep(2)
    driver.quit()
