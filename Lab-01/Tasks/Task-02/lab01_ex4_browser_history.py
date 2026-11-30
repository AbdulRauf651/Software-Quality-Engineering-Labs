# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 01 - Exercise 4: Browser History

from selenium import webdriver
import time

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 01 - Exercise 4")
print("-" * 30)

driver = webdriver.Chrome()

# open three pages one by one
driver.get("https://www.google.com")
time.sleep(2)
driver.get("https://www.wikipedia.org")
time.sleep(2)
driver.get("https://www.python.org")
time.sleep(2)

# go back two times
driver.back()
time.sleep(2)
driver.back()
time.sleep(2)
print("Title after back twice:", driver.title)

# go forward one time
driver.forward()
time.sleep(2)
print("Title after forward once:", driver.title)

driver.quit()
