# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 01 - Exercise 5: Refresh Verification

from selenium import webdriver
import time

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 01 - Exercise 5")
print("-" * 30)

driver = webdriver.Chrome()

driver.get("https://www.python.org")
time.sleep(2)

# title before refresh
title_before = driver.title
print("Title before refresh:", title_before)

# refresh the page
driver.refresh()
time.sleep(2)

# title after refresh
title_after = driver.title
print("Title after refresh:", title_after)

# compare both titles
if title_before == title_after:
    print("Title is same before and after refresh")
else:
    print("Title is different after refresh")

driver.quit()
