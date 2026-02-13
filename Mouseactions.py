from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
login=driver.find_element(By.XPATH,"(//a[@class='iyMZqb'])[1]")
#   to call mouse hover we need to call Actionchains classs
act=ActionChains(driver)
#it will move mouse pointer one point to another point
act.move_to_element(login).perform()
time.sleep(1)
driver.find_element(By.XPATH,"(//div[@class='UGv9Wf'])[3]").click()
time.sleep(2)