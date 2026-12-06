"""
SQE Lab 05 - Task 1
Use explicit waits for dynamically changing elements on DemoQA.
Student: Parkash Menghwal
"""
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"
driver = webdriver.Chrome()

try:
    driver.get(URL)
    wait = WebDriverWait(driver, 20)

    # Button becomes enabled after a delay.
    enable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    print("Enable After button is now clickable:", enable_button.text)
    enable_button.click()
    print("Enable After button clicked successfully.")

    # Button appears after a delay; wait until it is visible and clickable.
    visible_button = wait.until(
        EC.element_to_be_clickable((By.ID, "visibleAfter"))
    )
    print("Visible After button appeared:", visible_button.text)
    visible_button.click()
    print("Visible After button clicked successfully.")

    # This element is present on the page and its text color changes dynamically.
    color_element = wait.until(
        EC.visibility_of_element_located((By.ID, "colorChange"))
    )
    print("Color-change element is visible:", color_element.text)
    print("All explicit-wait checks completed.")

finally:
    driver.quit()
