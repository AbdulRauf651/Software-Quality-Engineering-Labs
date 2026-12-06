from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.get("https://www.python.org")
    driver.maximize_window()

    # Wait until the <header> element is present
    header = WebDriverWait(driver, 15).until(
        EC.presence_of_element_located((By.TAG_NAME, "header"))
    )

    header.screenshot("website_header.png")
    print("Header screenshot saved: website_header.png")

finally:
    driver.quit()