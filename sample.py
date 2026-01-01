import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\Program Files\Google\Chrome\Application\chromedriver.exe"))
driver.get("https://rahulshettyacademy.com/seleniumPractise/#/")
elements = driver.find_element(By.XPATH,"//div[@class='product']/following-sibling::div")
word = ""
for element in str(elements):
    word = word+element
    print(word)

time.sleep(5)