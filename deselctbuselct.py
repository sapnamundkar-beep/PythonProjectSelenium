import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("file:///C:/Users/sachin/Desktop/MYWipro/sap.html")
country=driver.find_element(By.XPATH,"//select[@id='1234']")
s=Select(country)

#s.select_by_visible_text("Ind")
#s.select_by_visible_text("US")
#s.select_by_visible_text("SRI")



#s.deselect_all()
#s.deselect_by_visible_text("US")
result=s.is_multiple
print(result)

if result:
    print("is multiple")
else:
    print("is not multiple")
time.sleep(5)