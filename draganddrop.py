from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://artoftesting.com/samplesiteforselenium")
time.sleep(1)
src=driver.find_element(By.XPATH,"//div[@id='targetDiv']")
dest=driver.find_element(By.XPATH,"//IMG[@id='myImage']")
act=ActionChains(driver)
act.drag_and_drop(src,dest).perform()
time.sleep(5)