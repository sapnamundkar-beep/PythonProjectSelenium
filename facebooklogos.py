from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/r.php?entry_point=login/")
result=False

try:
  result=driver.find_element(By.XPATH,"//img[@class='fb_logo _agiv img1']").is_displayed()
except:
    print("exception not handled ")

print(result)
'''if result:
    print("result is enabled")
else:
    print("result is not dispyed")'''