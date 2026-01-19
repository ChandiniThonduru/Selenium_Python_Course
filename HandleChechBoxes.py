import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)

driver.get("https://www.rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()

#1) Select specific check box
'''
driver.find_element(By.XPATH, "//input[@id='checkBoxOption1']").click()'''

#2) Selecting all check boxes based on requirement
'''
options = driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@Id, 'Option')]")

for i in options:
    i.click()'''

#3) Selecting required checkboxes
'''
options = driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@Id, 'Option')]")
for i in options:
    #print(type(i)) # i is a web element , so we need to get the string
    Option = i.get_attribute('value')
    if Option == "option1" or Option == "option3":
        i.click()'''
#4)Select Last two check boxes
'''
options = driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@Id, 'Option')]")
n = len(options)
for i in range(n-2, n):
    options[i].click()'''

#4)Select First two check boxes
'''
options = driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@Id, 'Option')]")
n = len(options)
for i in range(0, 2):
    options[i].click()'''

options = driver.find_elements(By.XPATH,"//input[@type='checkbox' and contains(@Id, 'Option')]")

for i in options:
    i.click()

time.sleep(5)
for i in options:
    if i.is_selected():
        i.click()

driver.quit()