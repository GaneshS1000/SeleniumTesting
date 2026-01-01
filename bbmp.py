from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

driver = webdriver.Chrome(service=Service(executable_path="C:\chrome\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://bbmp.gov.in/home")

class BBMP:
    __pageTitle = {'type':By.XPATH,'value':"/html/body/app-root/ion-app/ion-router-outlet/app-home/ion-content/div[3]/div[1]/div/div/div/h3"}
    