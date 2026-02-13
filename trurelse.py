import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.instagram.com/accounts/login/?hl=en")
re1=driver.find_element(By.XPATH,"//button[@class=' _aswp _aswr _aswu _asw_ _asx2']").is_enabled()
print(re1)
time.sleep(2)
