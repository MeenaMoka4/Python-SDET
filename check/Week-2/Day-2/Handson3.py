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
    login_button=driver.find_element(By.ID,"login-button")

    

    
    login_button.click()
    print("Clicked Submit")

    time.sleep(5)
    limkedin=driver.find_element(By.LINK_TEXT,"LinkedIn")

    print(linkedin.get_attribute("href"))
finally:
    driver.quit()

