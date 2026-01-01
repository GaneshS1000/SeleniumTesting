import traceback

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
try:
    service_obj = Service("C:\chrome\chromedriver-win64\chromedriver-win64\chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj)
    driver.get("https://tutorialsninja.com/demo/")
    driver.maximize_window()
    wait = WebDriverWait(driver, 50)
    wait.until(EC.presence_of_element_located((By.LINK_TEXT, "My Account")))
    driver.find_element(By.LINK_TEXT, "My Account").click()
    driver.find_element(By.LINK_TEXT, "Login").click()
    driver.find_element(By.ID,"input-email").send_keys("amit@mailinator.com")
    driver.find_element(By.ID,"input-password").send_keys("Amit@123")
    driver.find_element(By.XPATH,"/html/body/div[2]/div/div/div/div[2]/div/form/input").click()
    driver.find_element(By.LINK_TEXT,"Desktops").click()
    driver.find_element(By.LINK_TEXT,"Mac (1)").click()
    driver.find_element(By.XPATH,"/html/body/div[2]/div/div/div[2]/div/div/div[2]/div[2]/button[1]").click()
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html/body/header/div/div/div[3]/div/button")))
    driver.find_element(By.XPATH,"/html/body/header/div/div/div[3]/div/button").click()
    print("After clicking on cart")
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html/body/header/div/div/div[3]/div/ul/li[2]/div/p/a[2]")))
    driver.find_element(By.XPATH,"/html/body/header/div/div/div[3]/div/ul/li[2]/div/p/a[2]").click()
    #wait.until(EC.presence_of_element_located((By.XPATH,"/html/body/div[2]/div[2]/div/div[3]/div[2]/a")))
    wait.until(EC.element_to_be_clickable((By.XPATH,"/html/body/div[2]/div[2]/div/div[3]/div[2]/a")))
    driver.find_element(By.XPATH,"/html/body/div[2]/div[2]/div/div[3]/div[2]/a").click()

except:
    traceback.print_exc()
