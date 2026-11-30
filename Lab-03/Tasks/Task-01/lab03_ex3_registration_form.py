# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 03 - Exercise 3: Registration Form Basics

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 03 - Exercise 3")
print("-" * 30)

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(3)

# first name
first_name = driver.find_element(By.ID, "firstName")
first_name.send_keys("Abdul")

# last name
last_name = driver.find_element(By.ID, "lastName")
last_name.send_keys("Rauf")

# email
email = driver.find_element(By.ID, "userEmail")
email.send_keys("abdulrauf@example.com")

# gender (click the label because the radio is hidden)
gender = driver.find_element(By.XPATH, '//label[@for="gender-radio-1"]')
driver.execute_script("arguments[0].scrollIntoView();", gender)
gender.click()

# mobile number
mobile = driver.find_element(By.ID, "userNumber")
mobile.send_keys("3001234567")

time.sleep(2)

# verify the values
print("First name:", first_name.get_attribute("value"))
print("Last name:", last_name.get_attribute("value"))
print("Email:", email.get_attribute("value"))
print("Gender selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())
print("Mobile:", mobile.get_attribute("value"))

driver.quit()
