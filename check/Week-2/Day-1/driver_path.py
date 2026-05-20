from selenium import webdriver
from selenium.webdriver.chrome.service import Service #service is the readymate class

service=Service(executable_path=r"C:\Drivers\chromeedriver-win64\chromedriver.exe)")

driver = webdriver.Chrome(service=service)
