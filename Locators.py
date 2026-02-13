import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.find_element(By.XPATH,"//input[@id='email']").send_keys("abc123")
time.sleep(2)
driver.find_element(By.XPATH,"//input[@placeholder='Password']").send_keys("abc@1234")
driver.find_element(By.XPATH,"//button[@name='login']").click()
time.sleep(10)