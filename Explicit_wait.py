
from selenium import webdriver
from selenium.common import NoSuchElementException, ElementNotVisibleException, ElementNotSelectableException
from selenium.webdriver.common.by import By
from selenium.webdriver.edge.options import Options
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

service = Service("/Users/CH20381405/Documents/Python/edgedriver_mac64_m1/msedgedriver")
options = Options()
driver = webdriver.Edge(service = service, options = options)

myWait = WebDriverWait(driver,10, poll_frequency=2, ignored_exceptions=[NoSuchElementException, ElementNotVisibleException, Exception, ElementNotSelectableException])

driver.get("https://www.google.com")
driver.maximize_window()

searchbar = driver.find_element(By.NAME, "q")
searchbar.send_keys("Selenium")
searchbar.submit()

searchLink = myWait.until(EC.presence_of_element_located((By.XPATH, "//h3[text()='Selenium']")))
searchLink.click()
driver.quit()