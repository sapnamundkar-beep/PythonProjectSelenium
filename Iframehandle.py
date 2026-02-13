import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver=webdriver.Chrome()
driver.get("https://demo.automationtesting.in/Frames.html")
time.sleep(2)
singleiframe=driver.find_element(By.XPATH,"//iframe[@id='singleframe']")
driver.switch_to.frame(singleiframe)

INPUTIFRAME=driver.find_element(By.XPATH,"(//input[@type='text'])[1]")
INPUTIFRAME.send_keys("hello")

driver.switch_to.default_content()
time.sleep(5)

#nestediframe
iframeinsideiframe=driver.find_element(By.XPATH,"(//a[contains(text(),'Iframe')])[2]")
iframeinsideiframe.click()
time.sleep(2)
#switch to outer or parent iframe
parent_iframe=driver.find_element(By.XPATH,"//iframe[@src='MultipleFrames.html']")
driver.switch_to.frame(parent_iframe)
time.sleep(2)
child_iframe=driver.find_element(By.XPATH,"(//iframe[@src='SingleFrame.html'])[1]")

driver.switch_to.frame(child_iframe)
time.sleep(2)


INNERNESTEDELEMENT=driver.find_element(By.XPATH,"(//input[@type='text'])[1]")

INNERNESTEDELEMENT.send_keys("innernnestedelement")
time.sleep(2)
# Go back to outer iframe first (optional
driver.switch_to.parent_frame()

#main frame
driver.switch_to.default_content()
time.sleep(5)