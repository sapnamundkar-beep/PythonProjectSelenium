import time

from selenium import webdriver

driver=webdriver.Chrome()
driver.get("https://www.facebook.com/")

driver.maximize_window()
time.sleep(2)

driver.minimize_window()
time.sleep(2)

#driver.fullscreen_window()
time.sleep(5)
#driver.close()
print(driver.title)
print(driver.current_url)
driver.get("https://www.google.com/")
driver.back()
time.sleep(2)
driver.forward()
time.sleep(2)
driver.refresh()

#driver.quit()
