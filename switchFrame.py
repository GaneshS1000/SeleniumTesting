from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\Program Files\Google\Chrome\Application\chromedriver.exe"))
driver.get("https://www.amazon.in/")
driver.find_element(By.XPATH,'//*[@id="twotabsearchtextbox"]').send_keys("Oneplus")
driver.find_element(By.XPATH,"//*[@id='nav-search-submit-button']").click()
driver.find_element(By.XPATH,'//div[@id="nav-belt"]/following-sibling::div[@id="nav-flyout-iss-anchor"]').click()

