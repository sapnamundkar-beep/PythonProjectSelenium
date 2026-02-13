from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.instagram.com/")
time.sleep(2)
driver.find_element(By.XPATH,"//input[contains(@aria-label,'Phone number')]").send_keys("1234567890")
driver.find_element(By.XPATH,"//input[contains(@aria-label,'Password')]").send_keys("test123")
driver.find_element(By.XPATH,"//button[@type='submit']").click()
time.sleep(10)