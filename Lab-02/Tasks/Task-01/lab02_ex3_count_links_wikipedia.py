# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 02 - Exercise 3: Count Links on Wikipedia

from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 02 - Exercise 3")
print("-" * 30)

driver = webdriver.Chrome()
driver.get("https://www.wikipedia.org")
time.sleep(2)

# find all anchor (a) tags
links = driver.find_elements(By.TAG_NAME, "a")

print("Total links found:", len(links))

driver.quit()
