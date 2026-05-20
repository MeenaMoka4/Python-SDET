from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver=webdriver.Chrome()
driver.get("https://example.com")
driver.maximize_windows()
username_filed=driver.find_element(By.ID,"user-name")
username_filed.send_keys("secret_name")

username_filed=driver.find_element(By.NAME,"password")
username_filed.send_keys("secret_pass")

login_button=driver.find_element(By.CLASS_NAME,"btn-submit")

login_button.click()
driver.quit()


