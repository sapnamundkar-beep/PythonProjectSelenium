import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("file:///C:/Users/sachin/Desktop/CHECKBOXES.html")
allcheckboxes=driver.find_elements(By.XPATH,"//input[@type='checkbox']")
time.sleep(2)
for i in allcheckboxes:
    i.click()
time.sleep(2)

allcheckboxes.reverse()

for i in allcheckboxes:
    i.click()
time.sleep(7
           )




