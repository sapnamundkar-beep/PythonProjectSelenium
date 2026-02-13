from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
alllinks=driver.find_elements(By.XPATH,"//a")
print(len(alllinks))
for i in alllinks:
    print(i.text)
time.sleep(7)