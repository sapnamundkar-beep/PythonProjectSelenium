import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.instagram.com/")
logo=driver.find_element(By.XPATH,"//i[@data-visualcompletion='css-img']").is_displayed()
print(logo)
driver.save_screenshot("C:\\Users\\sachin\\Desktop\\sapnatest\\insta.png")
time.sleep(3)
logo1=driver.find_element(By.XPATH,"//button[@class=' _aswp _aswr _aswu _asw_ _asx2']")
logo1.screenshot("C:\\Users\\sachin\\Desktop\\sapnatest\\insta1.png")
time.sleep(3)

result1=driver.find_element(By.XPATH,"//button[@class=' _aswp _aswr _aswu _asw_ _asx2']").is_enabled()


print(result1)

if result1:
    print("is enabled")
else:
    print("is disabled")




time.sleep(5)