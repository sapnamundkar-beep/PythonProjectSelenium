from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
'''driver.find_element(By.XPATH,"//a[contains(text(),'Create new account')]").click()
driver.find_element(By.XPATH,"//input[@type='text']").send_keys("abc")
driver.find_element(By.XPATH,"(//input[@type='text'])[2]").send_keys("abcd")
driver.find_element(By.XPATH,"(//input[@type='text'])[5]").send_keys("8468965062")'''
#driver.find_element(By.XPATH,"//a[contains(text(),'Create new account')]").click()
time.sleep(2)
#driver.find_element(By.LINK_TEXT,"Forgotten password?").click()
#driver.find_element(By.PARTIAL_LINK_TEXT,"Forgotten").click()
#driver.find_element(By.ID,"email").send_keys("1234")
#driver.find_element(By.NAME,"email").send_keys("123er")
driver.find_element(By.CLASS_NAME,"_42ft").click()
time.sleep(15)

