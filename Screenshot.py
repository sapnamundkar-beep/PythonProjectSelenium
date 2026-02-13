import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.save_screenshot("C:\\Users\\sachin\\Desktop\\sapnatest\\abc.png")
time.sleep(5)