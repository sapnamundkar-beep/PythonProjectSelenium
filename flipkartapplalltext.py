import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
time.sleep(2)

search1=driver.find_element(By.XPATH,"//input[@name='q']")
time.sleep(2)
search1.send_keys("redmi note 12 pro")
search1.submit()

time.sleep(3)
gettext=driver.find_elements(By.XPATH,"//div[@class='RG5Slk']")
for i in gettext:
    print(i.text)


time.sleep(10)
