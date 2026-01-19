from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

services = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service=services, options=options)
driver.get("https://admin-demo.nopcommerce.com/login")

#Absolute Xpath
#driver.find_element(By.XPATH, "/html/body/div[6]/div/div/div/div/div[2]/div[1]/div/form/div[2]/div[1]/input").clear()
#driver.find_element(By.XPATH, "/html/body/div[6]/div/div/div/div/div[2]/div[1]/div/form/div[2]/div[1]/input").send_keys("Chandini@hmail.com")

#Relative Xpath
#driver.find_element(By.XPATH, "//*[@id='Email']").clear()
#driver.find_element(By.XPATH, "//*[@id='Email']").send_keys("Chandini@hmail.com")

#Or operator for testing any one condition
#driver.find_element(By.XPATH, "//*[@id='Email']").clear()
#driver.find_element(By.XPATH, "//*[@id='Email' or @name='Email']").send_keys("Chandini@hmail.com")

#and operator to check both conditions
#driver.find_element(By.XPATH, "//*[@id='Email']").clear()
#driver.find_element(By.XPATH, "//*[@id='Email' and @name='Email']").send_keys("Chandini@hmail.com")

#contains operator to check whether condition contains given value or not
#driver.find_element(By.XPATH, "//*[contains(@id,'mail')]").clear()
#driver.find_element(By.XPATH, "//*[contains(@id,'mail')]").send_keys("Chandini@hmail.com")

#starts-with operator to check whether condition starts with given value or not
driver.find_element(By.XPATH, "//*[starts-with(@id,'Em')]").clear()
driver.find_element(By.XPATH, "//*[starts-with(@id,'Em')]").send_keys("Chandini@hmail.com")

#text() operator to check the inner text(it woks on another website)#
#driver.find_element(By.XPATH, "//*[text()='Email']").clear()
#driver.find_element(By.XPATH, "//*[text()='Email']").send_keys("Chandini@hmail.com")

driver.quit()