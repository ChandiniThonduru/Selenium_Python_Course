from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)

driver.get("https://demo.nopcommerce.com")
driver.maximize_window()

#find Element(returns single web element)
#1)Locator matching with single web element
'''
element = driver.find_element(By.XPATH,"//input[@id='small-searchterms']")
element.send_keys("Apple Mac Book Pro")'''

#2)Locator Matching with multiple web elements
'''
element = driver.find_element(By.XPATH,"//div[@class='footer']//a")
print(element.text) #prints first link from footer "Sitemap" '''

#3) Element not available then find_element method throw NoSuchElementException
'''
login_element = driver.find_element(By.LINK_TEXT,"Log")
login_element.click()'''

#find_elements ->returns multiple web elements(that is list)

#1)Locator matching with single web element
'''
elements = driver.find_elements(By.XPATH,"//input[@id='small-searchterms']")
print(len(elements)) #returns 1 web element as list
elements[0].send_keys("Apple pro book")'''


#2)Locator Matching with multiple web elements
'''
elements = driver.find_elements(By.XPATH,"//div[@class='footer']//a")
print(len(elements))
print(elements[0].text) #prints first web element'''


#3) Element not available then No error

login_elements = driver.find_elements(By.LINK_TEXT,"Log")

driver.quit()