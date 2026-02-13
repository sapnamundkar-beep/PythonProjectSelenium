import time

from select import select
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/r.php?entry_point=login")
month=driver.find_element(By.XPATH,"//select[@id='month']")
s=Select(month)

#s.select_by_visible_text("Nov")
#s.select_by_index(1)
s.select_by_value("3")

s.select_by_value("4")

s.select_by_value("5")

#deselct
s.deselect_by_index(3)



time.sleep(5)