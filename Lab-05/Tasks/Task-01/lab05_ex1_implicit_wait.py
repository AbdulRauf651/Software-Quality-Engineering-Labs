# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 05 - Exercise 1: Implicit Wait

from selenium import webdriver
from selenium.webdriver.common.by import By

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 05 - Exercise 1")
print("-" * 30)

driver = webdriver.Chrome()

try:
    # wait up to 10 seconds for every find_element
    driver.implicitly_wait(10)

    driver.get("https://demoqa.com/dynamic-properties")

    # this button is enabled after a delay
    btn = driver.find_element(By.ID, "enableAfter")
    print("Button text:", btn.text)

finally:
    driver.quit()
