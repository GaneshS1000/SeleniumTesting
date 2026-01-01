import time

from selenium import webdriver

from selenium.webdriver.firefox.service import Service
from selenium.webdriver.firefox import options

'''
browserInstOptions = options.Options()
browserInstOptions._binary_location=r"C:\Program Files\Mozilla Firefox\firefox.exe"
browserInstOptions.debugger_address = "127.0.0.1:9222"
print(vars(browserInstOptions))
driver = webdriver.Firefox(service=Service(executable_path=r"C:\Program Files\Mozilla Firefox\geckodriver.exe", service_args=["--allow-system-access"]), options=browserInstOptions)
'''
driver = webdriver.Firefox(service=Service(executable_path=r"C:\Program Files\Mozilla Firefox\geckodriver.exe", service_args=["--marionette-port", "2828", "--connect-existing"]))
driver.get("https://makemytrip.com")
driver.maximize_window()
time.sleep(10)
driver.close()
