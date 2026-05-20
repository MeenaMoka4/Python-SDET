from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
driver=webdriver.Chrome()

try:
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    time.sleep(5)

    user=driver.find_element(By.ID,"username")
    user.send_keys("standard_user")

    pw = driver.find_element(By.NAME,"password")
    pw.send_keys("secret_sauce")
    time.sleep(5)
    

    button=driver.find_element(By.TAG_NAME,"button")
    button.click()
    time.sleep(20)
finally:
    driver.quit()

