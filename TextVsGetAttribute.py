from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)

driver.get("https://demo.nopcommerce.com/login")
driver.maximize_window()

email = driver.find_element(By.XPATH,"//input[@id='Email']")
email.clear()
email.send_keys("abc@gmail.com")
print("result using text", email.text) #text will return inner text of the element
print("result using get_attribute:",email.get_attribute("value")) #returns value of element


button = driver.find_element(By.XPATH,"//button[normalize-space()='Log in']")
print("result of text",button.text)
print("result of get_attribute:", button.get_attribute("value"))
print("result of get_attribute:", button.get_attribute("type"))
driver.quit()