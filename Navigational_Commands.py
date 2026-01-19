from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)

driver.get("https://www.snapdeal.com")
driver.get("https://www.amazon.com")
driver.back() #goto snapdeal
driver.forward() #goto amazon
driver.refresh()
driver.quit()