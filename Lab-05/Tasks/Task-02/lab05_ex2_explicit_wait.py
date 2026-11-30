# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 05 - Exercise 2: Explicit Wait

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 05 - Exercise 2")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver, 15)

    # wait until the button is clickable
    btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    btn.click()
    print("Button clicked after it became clickable.")

    # wait until the color change element is visible
    elem = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
    print("Color change element visible:", elem.text)

finally:
    driver.quit()
