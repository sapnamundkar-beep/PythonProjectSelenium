from selenium import webdriver
import time
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")
time.sleep(2)
#values=driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]").get_attribute("aria-label")
#values1=driver.find_element(By.XPATH,"//a[contains(text(),'Forgotten')]").text
UN=driver.find_element(By.XPATH,"//input[contains(@placeholder,'phone number')]")
UN.send_keys("SAPNA")
UN.clear()
time.sleep(5)
PW=driver.find_element(By.XPATH,"//input[@type='password']")
PW.send_keys("sap123")
PW.clear()
PW.send_keys("123@as")

textvalue=driver.find_element(By.XPATH,"//button[@name='login']").text
print(textvalue)
getvalues=driver.find_element(By.XPATH,"//input[@type='password']").get_attribute("placeholder")
print(getvalues)

#print(values1)
time.sleep(2)
UN.send_keys("LAMBE")
time.sleep(5)