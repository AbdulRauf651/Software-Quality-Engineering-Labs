# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 02 - Exercise 5: Find Text Inputs with CSS Selector

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 02 - Exercise 5")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")
time.sleep(3)

# find all input elements of type text
inputs = driver.find_elements(By.CSS_SELECTOR, 'input[type="text"]')

print("Total text inputs found:", len(inputs))

# print id of each input
for box in inputs:
    print("Input id:", box.get_attribute("id"))

driver.quit()
