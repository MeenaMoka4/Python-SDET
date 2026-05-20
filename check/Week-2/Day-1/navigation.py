from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
#import time

driver=webdriver.Chrome()
driver.get("https://google.com")
WebDriverWait(driver,20)
driver.get("https://youtube.com")
WebDriverWait(driver,20)
driver.back()
#driver.forward()
WebDriverWait(driver,20)#time.sleep(20 and remove line 2)
driver.quit()