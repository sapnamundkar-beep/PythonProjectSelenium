import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/r.php?entry_point=login/")
result=driver.find_element(By.XPATH,"(//label['Female'])[1]").is_selected()
print(result)

if result:
    print("Elemet is seeleted")
else:
    print("element not found")

