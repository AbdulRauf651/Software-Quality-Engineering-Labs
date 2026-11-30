# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 04 - Exercise 3: Prompt Dialog

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 04 - Exercise 3")
print("-" * 30)

driver = webdriver.Chrome()

try:
    driver.get("https://demoqa.com/alerts")

    # click the prompt button (the id on this page is spelled promtButton)
    driver.find_element(By.ID, "promtButton").click()

    WebDriverWait(driver, 10).until(EC.alert_is_present())
    prompt = driver.switch_to.alert

    print("Prompt message:", prompt.text)

    # type my name and press OK
    prompt.send_keys("Abdul Rauf")
    prompt.accept()

    # read the result shown on the page
    result = driver.find_element(By.ID, "promptResult")
    print("Prompt response:", result.text)

    # check that my name is in the result
    if "Abdul Rauf" in result.text:
        print("Name appears in the response text")
    else:
        print("Name not found in the response text")

finally:
    driver.quit()
