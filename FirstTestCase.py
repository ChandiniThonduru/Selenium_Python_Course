# TestCase
# 1) Open Web Browser(Chrome/Microsoft Edge)
# 2) Open URL : https://opensource-demo.orangehrmlive.com/
# 3) Enter Username(Admin)
# 4) Enter Password(admin123)
# 5) Click on Login
# 6) Capture title of the Home Page (Actual title)
# 7) Verify the title of the page: OrangeHRM (Expected)
# 8) Close Browser.


from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

service = Service("/Users/CH20381405/Documents/Python/chromedriver_mac64/chromedriver")
options = Options()
driver = webdriver.Chrome(service = service, options = options)
driver.get("https://opensource-demo.orangehrmlive.com/")
driver.find_element(By.NAME,"txtUsername").send_keys("Admin")
driver.find_element(By.ID,"txtPassword").send_keys("admin123")
driver.find_element(By.ID, "Submit").click()
act_ele = driver.title
exp_ele = "OrangeHRM"

if act_ele == exp_ele:
    print("Test Case Passed")
else:
    print("Test Case Failed")

driver.close()
