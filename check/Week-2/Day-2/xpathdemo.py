from selenium import webdriver
from selenium.webdriver.common.by import By
import time

#Launch Chrome browser
driver=webdriver.Chrome()

#Open website
driver.get("https://testautomationpractice.blogspot.com/")

#Maximize browser
driver.maximize_window()

time.sleep(2)

#===========================================

name_feild=driver.find_element(
    By.XPATH,
    "//input[contains(@id,'name')]"
)

name_feild.send_keys("Meena")
print("contains() XPATH executed")

#==========================================
# 3 text()== Exact visible text match
#==========================================

wiki_link=driver.find_element(
    By.XPATH,
    "//a[text()='GUI Elements']"
)

print("Exact text matched:",wiki_link.text)

#===============================================
# 4 normalize-space()
# Removes unnecessary spaces
#===============================================

header=driver.find_element(
    By.XPATH,
    "//h1[normalize-space()='Automation Testing Practice']"

)

print("normalize-space() executed:",header.text)


#=============================================================================
# 5 parent axis
#Move one level upward
#====================================================

parent_element=driver.find_element(
    By.XPATH,
    "//input[@id='name']/parent::div"
)

print("Parent axis executed")

ancestor_element=driver.find_element(
    By.XPATH,
    //p[contains(text(),'Section 1')]/ancestor::div[@class='widget-content']
)

print("Ancestor axis executed")


#======================================================================================================
#7. Child axis
#/: Steps down exactly one level in the HTML tree structure
#