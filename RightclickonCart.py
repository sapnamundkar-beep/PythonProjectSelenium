from selenium import webdriver
import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.get("https://www.flipkart.com/")
cart=driver.find_element(By.XPATH,"(//a[@title='Cart'])[1]")
act=ActionChains(driver)
act.move_to_element(cart).context_click().perform()
time.sleep(5)


