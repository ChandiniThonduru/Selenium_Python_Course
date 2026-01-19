import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)

driver.get("https://demo.nopcommerce.com/")

#1) Access link page
'''
driver.find_element(By.LINK_TEXT,"Digital downloads").click()
'''
#2) Find the number of links in given page
elements = driver.find_elements(By.XPATH,"//a")

print(len(elements))

for i in elements:
    print(i.text)

driver.quit()