import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.maximize_window()

driver.find_element(By.LINK_TEXT, "OrangeHRM, Inc").click()

time.sleep(5)

#close single browser window
#driver.close()

#close multiple browser windows at one time(this will kill the process)
driver.quit()
