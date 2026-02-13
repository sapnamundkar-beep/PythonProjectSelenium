from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
login=driver.find_element(By.XPATH,"(//a[@class='iyMZqb'])[1]")
act=ActionChains(driver)
act.click(login).perform()
time.sleep(5)