#find total number of broken links. Here we will use requests module
# to send and receive the response code

import requests
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)
driver.get("http://www.deadlinkcity.com/")
driver.maximize_window()

all_links = driver.find_elements(By.TAG_NAME,"a")
print(len(all_links))

count = 0

for link in all_links:
    url = link.get_attribute("href")
    try:
        res = requests.head(url)
    except:
        None

    if res.status_code >= 400:
        print(url + " is a Broken Link")
        count += 1
    else:
        print(url + "is a Valid link")
print("Total number of broken links", count)
driver.quit()