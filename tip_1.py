import time
import os
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service

service = Service(executable_path=ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

# Open page login
driver.get("https://preview.colorlib.com/theme/bootstrap/login-form-18/")

#in login
username_field = driver.find_element("xpath", "//input[@placeholder='Username']")
username_field.send_keys(os.environ["LOGIN"])

#in password
password_field = driver.find_element("xpath", "//input[@placeholder='Password']")
password_field.send_keys(os.environ["PASSWORD"])

time.sleep(3)