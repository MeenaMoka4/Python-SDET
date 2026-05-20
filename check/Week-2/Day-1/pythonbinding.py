from selenium import webdriver #importing webdriver 
from selenium.webdriver.common.keys import Keys# Keys class provide keys into keyboard
from selenium.webdriver.common.by import By #By class used to locate element within a document 

driver=webdriver.Chrome()#instance of the webdriver
driver.get("https://www.python.org")
assert "Python" in driver.title#conforming the title 
elem=driver.find_element(By.NAME,"q")
elem.clear()
elem.send_keys("pycon")
elem.send_keys(Keys.RETURN)
assert "NO results found" not in driver.page_source
driver.close()