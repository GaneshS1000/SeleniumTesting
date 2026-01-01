import time
import traceback

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.firefox.service import Service
from selenium.webdriver.edge import options


browserInstOptions = options.Options()
browserInstOptions._binary_location=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
browserInstOptions.add_argument('--headless')
#browserInstOptions.debugger_address = "127.0.0.1:9222"
print(vars(browserInstOptions))
driver = webdriver.Edge(options=browserInstOptions)
#driver = webdriver.Firefox(service=Service(executable_path=r"C:\Program Files\Mozilla Firefox\geckodriver.exe", service_args=["--allow-system-access"]), options=browserInstOptions)
#driver = webdriver.Firefox(service=Service(executable_path=r"C:\Program Files\Mozilla Firefox\geckodriver.exe", service_args=["--marionette-port", "2828", "--connect-existing"]))
try:
    driver.get("https://ndtv.com")
    print(driver.title)
    driver.maximize_window()
    time.sleep(5)
    world = driver.find_element(By.XPATH, "/html/body/div[4]/nav/div/div/div/nav/ul/li[4]/a")
    driver.execute_script("arguments[0].click();",world)
    #time.sleep(10)
    print(driver.title)
except:
    traceback.print_exc()
driver.close()
