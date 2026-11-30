# Name: Abdul Rauf
# ID: bse-24f-646
# Lab 04 - Lab Task: Handle all three alert types

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

print("Name: Abdul Rauf")
print("ID: bse-24f-646")
print("Lab 04 - Lab Task")
print("-" * 30)

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.get("https://demoqa.com/alerts")

    # ---------- 1) Simple alert ----------
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert
    print("Simple alert text:", alert.text)
    alert.accept()
    print("Simple alert accepted.")
    print("-" * 30)

    # ---------- 2) Confirm dialog ----------
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())
    confirm = driver.switch_to.alert
    print("Confirm text:", confirm.text)
    confirm.dismiss()   # Cancel
    confirm_result = driver.find_element(By.ID, "confirmResult")
    print("Confirm result on page:", confirm_result.text)
    print("-" * 30)

    # ---------- 3) Prompt dialog ----------
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    print("Prompt message:", prompt.text)
    prompt.send_keys("Abdul Rauf")
    prompt.accept()
    prompt_result = driver.find_element(By.ID, "promptResult")
    print("Prompt response on page:", prompt_result.text)

    if "Abdul Rauf" in prompt_result.text:
        print("Name appears in the response text")

finally:
    driver.quit()
