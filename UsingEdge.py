

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

services = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service=services, options=options)
driver.get("https://admin-demo.nopcommerce.com/login")
driver.find_element(By.NAME, "Email").clear()
driver.find_element(By.NAME, "Email").send_keys("admin@yourstore.com")
driver.find_element(By.NAME, "Password").clear()
driver.find_element(By.NAME, "Password").send_keys("admin")
driver.find_element(By.CLASS_NAME,"button-1.login-button").click()

act_tit = driver.title
exp_tit = "Dashboard / nopCommerce administration"

if act_tit == exp_tit:
    print("Passed")
else:
    print("Failed")
    print(act_tit)

driver.quit()