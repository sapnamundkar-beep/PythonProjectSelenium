import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/r.php?entry_point=login")
time.sleep(2)
year=driver.find_element(By.XPATH,"//select[@id='year']")

y=Select(year)
y.select_by_index(1)

#print(y.first_selected_option.text)
allyears=y.options
for i in allyears:
    print(i.text)

time.sleep(2)
