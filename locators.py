from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service


services = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service=services, options=options)


driver.get("https://demo.nopcommerce.com/")
driver.maximize_window()

#id & name
driver.find_element(By.ID, "small-searchterms").send_keys("Lenovo Thinkpad X1 Carbon Laptop")
driver.find_element(By.NAME, "q").send_keys("Lenovo Thinkpad X1 Carbon Laptop")

#link & PartialLink

driver.find_element(By.LINK_TEXT,"Register").click()
driver.find_element(By.PARTIAL_LINK_TEXT,"Reg").click()

#Class Name & Tag Name
'''
sliders = driver.find_element(By.CLASS_NAME, "homeslider-container")
print(len(sliders))'''

links = driver.find_elements(By.TAG_NAME, "a")
print(len(links)) #total no. of links in home page


driver.close() #Close one window at a time
driver.quit() #Close the Whole browser
