from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://practice.expandtesting.com/register")
    driver.maximize_window()

    wait.until(EC.presence_of_element_located((By.ID, "username"))).send_keys("testuser123")
    driver.find_element(By.ID, "password").send_keys("Password123")
    driver.find_element(By.ID, "confirmPassword").send_keys("Different123")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    msg = wait.until(EC.visibility_of_element_located((By.ID, "flash")))
    print("Validation message:", msg.text)

    driver.save_screenshot("task21_password_mismatch.png")
    print("Evidence saved: task21_password_mismatch.png")
finally:
    driver.quit()