from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("file:///C:/Users/sachin/Desktop/MYWipro/sample2.html")
time.sleep(2)
#driver.find_element(By.TAG_NAME,"input").send_keys("abc")
#driver.find_element(By.TAG_NAME,"input").send_keys("abcd123")
time.sleep(5)