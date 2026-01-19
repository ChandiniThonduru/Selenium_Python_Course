from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

services = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service=services, options=options)
driver.get("https://money.rediff.com/gainers/bse/daily/groupa")

#self keyword
txt_msg = driver.find_element(By.XPATH, "//a[normalize-space()='Five-Star Business F']/self::a").text
print(txt_msg)

#parent element
txt_msg = driver.find_element(By.XPATH, "//a[normalize-space()='Five-Star Business F']/parent::td").text
print(txt_msg)

#one child
txt_msg = driver.find_element(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/child::td[contains(text(),'A')]").text
print(txt_msg)

#multiple childs
txt_msg = driver.find_elements(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/child::td")
print(len(txt_msg))

#ancestor element
txt_msg = driver.find_element(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr").text
print(txt_msg)

#descendant element
txt_msg = driver.find_elements(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/descendant::*")
print("descendant ",len(txt_msg))

#following element
txt_msg = driver.find_elements(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/following::*")
print("following ",len(txt_msg))

#preceding element
txt_msg = driver.find_elements(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/preceding::*")
print("preceding ",len(txt_msg))

#following-sibling
txt_msg = driver.find_elements(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/following-sibling::*")
print("following-sibling ",len(txt_msg))

#preceding sibling
txt_msg = driver.find_elements(By.XPATH, "//a[normalize-space()='Five-Star Business F']/ancestor::tr/preceding-sibling::*")
print("preceding-sibling",len(txt_msg))

driver.quit()