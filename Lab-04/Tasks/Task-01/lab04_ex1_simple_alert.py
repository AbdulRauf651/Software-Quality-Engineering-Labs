# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 04 - Exercise 1: Simple Alert

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 04 - Exercise 1")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # click the button to show the alert
    driver.find_element(By.ID, "alertButton").click()

    # wait for the alert and switch to it
    WebDriverWait(driver, 10).until(EC.alert_is_present())
    alert = driver.switch_to.alert

    print("Alert text:", alert.text)
    alert.accept()   # press OK
    print("Alert accepted.")

finally:
    driver.quit()
