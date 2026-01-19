from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)
driver.get("https://demo.nopcommerce.com/register")
driver.maximize_window()

#is_displayed() is_enabled()
searchbox = driver.find_element(By.XPATH, "//input[@id='small-searchterms']")
print("Displayed Status:", searchbox.is_displayed()) #true
print("enabled Status:", searchbox.is_enabled()) #true

#is_selected - for radio buttons and check boxes
rd_male = driver.find_element(By.XPATH, "//input[@id='gender-male']")
rd_female = driver.find_element(By.XPATH, "//input[@id='gender-female']")

print(rd_male.is_selected())
rd_male.click()
print(rd_male.is_selected())
print(rd_female.is_selected())
rd_female.click()
print(rd_female.is_selected())

driver.quit()