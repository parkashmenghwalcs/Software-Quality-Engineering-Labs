from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
import time

# Exercise 3: Registration Form Basics
# Demo form: https://demoqa.com/automation-practice-form

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    # Remove the page's fixed advertisement/footer if it covers controls.
    driver.execute_script("""
        document.querySelectorAll('footer, #fixedban').forEach(el => el.remove());
    """)

    first_name = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))
    first_name.send_keys("Parkash")

    last_name = driver.find_element(By.ID, "lastName")
    last_name.send_keys("Menghwal")

    email = driver.find_element(By.ID, "userEmail")
    email.send_keys("parkash.test@example.com")

    # Select a gender option through its associated label.
    gender_label = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    )
    driver.execute_script("arguments[0].click();", gender_label)

    mobile = driver.find_element(By.ID, "userNumber")
    mobile.send_keys("03001234567")

    # Verify the entered values and selected gender.
    assert first_name.get_attribute("value") == "Parkash"
    assert last_name.get_attribute("value") == "Menghwal"
    assert email.get_attribute("value") == "parkash.test@example.com"
    assert mobile.get_attribute("value") == "03001234567"
    assert driver.find_element(By.ID, "gender-radio-1").is_selected()

    print("Exercise 3: Registration Form Basics")
    print("First Name:", first_name.get_attribute("value"))
    print("Last Name:", last_name.get_attribute("value"))
    print("Email:", email.get_attribute("value"))
    print("Gender: Male")
    print("Mobile:", mobile.get_attribute("value"))
    print("Verification: All entered values and gender selection are correct.")
    print("STATUS: PASSED")

except Exception as error:
    print("STATUS: FAILED")
    print("Error:", error)
    raise
finally:
    time.sleep(2)
    driver.quit()
