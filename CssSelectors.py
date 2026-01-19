

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
services = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service=services, options=options)

driver.get("https://www.facebook.com/")

# tagname & Id(tagname#IdValue)
#driver.find_element(By.CSS_SELECTOR, "input#email").send_keys("abc") #or
#driver.find_element(By.CSS_SELECTOR, "#email").send_keys("abc")

#tagName & ClassName(tagname.ClassValue)
#driver.find_element(By.CSS_SELECTOR, "input.inputtxt").send_keys("abc") #or
#driver.find_element(By.CSS_SELECTOR, ".inputtxt").send_keys

#tagName & Attribute(tagname[attributeName = value])
try:
    driver.WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[placeholder='Mobile number or email address']"))).send_keys("abc")
finally:
    driver.quit()

