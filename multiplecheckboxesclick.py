from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("file:///C:/Users/sachin/Desktop/CHECKBOXES.html")
allcheckboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
for i in allcheckboxes:
    i.click()
    time.sleep(3)
