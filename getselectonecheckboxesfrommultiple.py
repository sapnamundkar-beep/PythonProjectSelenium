from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("file:///C:/Users/sachin/Desktop/CHECKBOXES.html")
allcheckboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
time.sleep(2)
count=1
for i in allcheckboxes:
    if count!=6:
        i.click()
    count+=1
time.sleep(5)

