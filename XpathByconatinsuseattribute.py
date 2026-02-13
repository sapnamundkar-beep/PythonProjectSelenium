from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]").send_keys("abc123")
driver.find_element(By.XPATH,"//input[contains(@class,'6luy _9npi')]").send_keys("abcd@1234")
time.sleep(5)
driver.find_element(By.XPATH,"//button[contains(text(),'Log')]").click()
time.sleep(5)
#driver.find_element(By.XPATH,"//button[contains(@class,'6lth _4jy6')]").click()
#driver.find_element(By.XPATH,"//a[contains(text(),'Forgotten')]").click()
