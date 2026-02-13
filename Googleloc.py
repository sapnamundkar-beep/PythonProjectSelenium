import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.google.com/")
driver.find_element(By.XPATH,"//textarea[@aria-label='Search']").send_keys("destinationsof pune")
time.sleep(5)