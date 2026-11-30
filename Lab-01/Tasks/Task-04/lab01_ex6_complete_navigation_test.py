# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 01 - Exercise 6: Complete Navigation Test

from selenium import webdriver
import time

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 01 - Exercise 6")
print("-" * 30)

driver = webdriver.Chrome()
driver.maximize_window()

# first website
driver.get("https://www.google.com")
print("First website title:", driver.title)
print("First website url:", driver.current_url)
time.sleep(2)

# second website
driver.get("https://www.wikipedia.org")
print("Second website title:", driver.title)
print("Second website url:", driver.current_url)
time.sleep(2)

# back
driver.back()
time.sleep(2)
print("Title after back:", driver.title)

# forward
driver.forward()
time.sleep(2)
print("Title after forward:", driver.title)

# refresh
driver.refresh()
time.sleep(2)
print("Title after refresh:", driver.title)

driver.quit()
