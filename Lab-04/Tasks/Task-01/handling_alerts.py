
"""
SQE Lab 04 - Handling Alerts & Pop-ups
Student: Parkash Menghwal
Task 1: Handle simple alert, confirmation dialog, and prompt dialog.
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

    # 1. Simple JavaScript alert: read the message and press OK.
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())

    alert = driver.switch_to.alert
    print("SIMPLE ALERT")
    print("Alert text:", alert.text)
    alert.accept()
    print("Action: Alert accepted (OK)")

    # 2. Confirmation dialog: read the message and press Cancel.
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())

    confirm = driver.switch_to.alert
    print("\nCONFIRM DIALOG")
    print("Confirm text:", confirm.text)
    confirm.dismiss()

    confirm_result = wait.until(
        EC.visibility_of_element_located((By.ID, "confirmResult"))
    )

    print("Action: Confirmation dismissed (Cancel)")
    print("Page result:", confirm_result.text)

    # 3. Prompt dialog: enter the student's name and press OK.
    prompt_button = wait.until(
        EC.element_to_be_clickable((By.ID, "promtButton"))
    )

    driver.execute_script(
        "arguments[0].scrollIntoView({block: 'center'});",
        prompt_button
    )
    time.sleep(1)

    try:
        prompt_button.click()
    except ElementClickInterceptedException:
        driver.execute_script("arguments[0].click();", prompt_button)

    wait.until(EC.alert_is_present())

    prompt = driver.switch_to.alert
    print("\nPROMPT DIALOG")
    print("Prompt message:", prompt.text)

    prompt.send_keys(STUDENT_NAME)
    prompt.accept()

    prompt_result = wait.until(
        EC.visibility_of_element_located((By.ID, "promptResult"))
    )

    print("Entered name:", STUDENT_NAME)
    print("Page response:", prompt_result.text)

finally:
    driver.quit()
