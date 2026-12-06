"""
SQE Lab 05 - Task 2
Compare implicit and explicit wait timing for a dynamic element.
Student: Parkash Menghwal

Important: implicit wait applies to element location. It does not wait for an
element to become enabled/clickable. Explicit wait can wait for that condition.
"""
from time import perf_counter
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"
driver = webdriver.Chrome()

try:
    driver.get(URL)

    # Measure locating the element with a 10-second implicit wait.
    driver.implicitly_wait(10)
    start = perf_counter()
    button = driver.find_element(By.ID, "enableAfter")
    implicit_seconds = perf_counter() - start
    print(f"Implicit wait - element located in {implicit_seconds:.2f} seconds")
    print("Button enabled immediately after locating:", button.is_enabled())

    # Disable implicit wait to keep the explicit-wait measurement independent.
    driver.implicitly_wait(0)
    wait = WebDriverWait(driver, 15)
    start = perf_counter()
    clickable_button = wait.until(
        EC.element_to_be_clickable((By.ID, "enableAfter"))
    )
    explicit_seconds = perf_counter() - start
    print(f"Explicit wait - button became clickable in {explicit_seconds:.2f} seconds")
    print("Button enabled after explicit wait:", clickable_button.is_enabled())

    print("\nCOMPARISON")
    print("Implicit wait checks whether an element can be located in the DOM.")
    print("Explicit wait checks a particular condition, such as clickability.")
    print("Explicit wait is more precise for dynamic interactions.")

finally:
    driver.quit()
