
"""
SQE Lab 04 - Handling Alerts & Pop-ups
Student: Parkash Menghwal
Task 3: Enter student name in prompt and verify webpage response.
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import ElementClickInterceptedException
import time

URL = "https://demoqa.com/alerts"
STUDENT_NAME = "Parkash Menghwal"

driver = webdriver.Chrome()

try:
    driver.get(URL)
    wait = WebDriverWait(driver, 15)

    # Locate the Prompt button.
    prompt_button = wait.until(
        EC.presence_of_element_located((By.ID, "promtButton"))
    )

    # Scroll the button into the center of the screen.
    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        prompt_button
    )
    time.sleep(2)

    # Click normally, with JavaScript fallback.
    try:
        prompt_button.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", prompt_button)

    # Wait for the prompt dialog.
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("PROMPT DIALOG")
    print("Prompt message:", prompt.text)

    # Enter student name and accept.
    prompt.send_keys(STUDENT_NAME)
    prompt.accept()

    # Verify the name on the webpage.
    prompt_result = wait.until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Entered name:", STUDENT_NAME)
    print("Page response:", prompt_result.text)

    assert STUDENT_NAME in prompt_result.text
    print("TEST RESULT: PASS")

finally:
    driver.quit()
