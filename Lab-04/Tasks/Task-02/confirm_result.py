"""
SQE Lab 04 - Task 2
Dismiss the confirmation dialog and print the page result.
Student: Parkash Menghwal
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
try:
    driver.get("https://demoqa.com/alerts")
    driver.find_element(By.ID, "confirmButton").click()

    WebDriverWait(driver, 15).until(EC.alert_is_present())
    dialog = driver.switch_to.alert
    print("Dialog message:", dialog.text)
    dialog.dismiss()

    result = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located((By.ID, "confirmResult"))
    )
    print("Confirmation result:", result.text)
finally:
    driver.quit()
