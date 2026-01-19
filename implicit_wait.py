import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)
driver.implicitly_wait(10)

driver.get("https://www.google.com")
driver.maximize_window()

searchbar = driver.find_element(By.NAME, "q")
searchbar.send_keys("Selenium")
searchbar.submit()

#time.sleep(10)
driver.find_element(By.XPATH, "//h3[text()='Selenium']").click()

#time.sleep(10)
driver.quit()