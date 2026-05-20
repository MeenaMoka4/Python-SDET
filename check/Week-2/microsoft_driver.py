from selenium import webdriver

driver = webdriver.Edge()#we can use  chrome too
driver.maximize_window()#maximize the window
driver.get("https://google.com")#Uses auto time of 3 sec
print(driver.title)
driver.quit


#python command->selenium API->HTTP request->chrome Browser