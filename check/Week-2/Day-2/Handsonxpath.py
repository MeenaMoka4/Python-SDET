from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver=webdriver.Chrome()

try:
    driver.get("https://practicetestautomation.com/practice-test-login/")
    driver.maximize_window()
    time.sleep(5)

    user=driver.find_element(By.ID,"username")
    user.send_keys("Student")

    pw = driver.find_element(By.NAME,"password")
    pw.send_keys("Password123")
    time.sleep(5)
    filed_check=driver.find_element(By.CLASS_NAME,"btn")
    print("Class validation successful base detected:",filed_check.tag_name)

    lin=driver.find_element(By.LINK_TEXT,"Privacy Policy")
    print("Link test discovered",lin.get_attribute("href"))

    button=driver.find_element(By.TAG_NAME,"button")
    button.click()
    time.sleep(20)
finally:
    driver.quit()

