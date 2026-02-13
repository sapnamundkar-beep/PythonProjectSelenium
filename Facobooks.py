import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
driver.forward()
time.sleep(2)
driver.get("https://www.google.com/")
driver.back()
time.sleep(2)
UN=driver.find_element(By.XPATH,"//input[@type='text']")
UN.send_keys("sapna123")
time.sleep(2)
UN.clear()
UN.send_keys("sanu12345")
time.sleep(2)
PW=driver.find_element(By.XPATH,"//input[@id='pass']")
PW.send_keys("12345sa")
time.sleep(2)
PW.clear()
PW.send_keys("sapna334566")
time.sleep(2)
driver.find_element(By.XPATH,"//button[contains(text(),'Log in')]").click()
time.sleep(5)
time.sleep(2)
getvalues=driver.find_element(By.XPATH,"//input[@type='text']").get_attribute("placeholder")
print(getvalues)
time.sleep(2)
gettext=driver.find_element(By.XPATH,"//a[contains(text(),'Forgotten password')]").text
print(gettext)
time.sleep(2)
print(driver.title)
print(driver.current_url)
#driver.maximize_window()
time.sleep(2)
#driver.minimize_window()

time.sleep(2)


time.sleep(3)
driver.quit()