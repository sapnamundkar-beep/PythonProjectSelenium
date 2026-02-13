from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]").send_keys("abc123")
time.sleep(5)
driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]").clear()
driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]").send_keys("abc")
time.sleep(2)
un=driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]")
un.send_keys("acd")
time.sleep(2)
un.clear()

time.sleep(2)
