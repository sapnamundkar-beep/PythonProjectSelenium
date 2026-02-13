from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.google.com/")
logo=driver.find_element(By.XPATH,"//div[@class='k1zIA rSk4se']")
logo.screenshot("C:\\Users\\sachin\\Desktop\\sapnatest\\abc2.png")

time.sleep(5)