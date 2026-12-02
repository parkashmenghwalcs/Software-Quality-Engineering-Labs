from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Exercise 5: Radio Button Selection
# DemoQA registration form provides Male, Female, and Other radio options.

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 15)

try:
    driver.get("https://demoqa.com/automation-practice-form")
    driver.maximize_window()

    driver.execute_script("""
        document.querySelectorAll('footer, #fixedban').forEach(el => el.remove());
    """)

    male_label = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='gender-radio-1']"))
    )
    driver.execute_script("arguments[0].click();", male_label)

    male = driver.find_element(By.ID, "gender-radio-1")
    female = driver.find_element(By.ID, "gender-radio-2")
    other = driver.find_element(By.ID, "gender-radio-3")

    print("After selecting Male:")
    print("Male:", male.is_selected())
    print("Female:", female.is_selected())
    print("Other:", other.is_selected())
    assert male.is_selected()

    female_label = wait.until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, "label[for='gender-radio-2']"))
    )
    driver.execute_script("arguments[0].click();", female_label)

    print("After selecting Female:")
    print("Male:", male.is_selected())
    print("Female:", female.is_selected())
    print("Other:", other.is_selected())

    assert female.is_selected()
    assert not male.is_selected()
    assert not other.is_selected()

    print("Verification: Only one radio option in the group is selected.")
    print("STATUS: PASSED")

except Exception as error:
    print("STATUS: FAILED")
    print("Error:", error)
    raise
finally:
    time.sleep(2)
    driver.quit()
