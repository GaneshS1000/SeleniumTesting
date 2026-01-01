import traceback

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
import time
try:
    service_obj = Service("C:\chrome\chromedriver-win64\chromedriver-win64\chromedriver.exe")
    driver = webdriver.Chrome(service=service_obj)
    driver.get("https://tutorialsninja.com/demo/")
    driver.maximize_window()
    wait = WebDriverWait(driver,10)
    wait.until(EC.presence_of_element_located((By.LINK_TEXT,"My Account")))
    driver.find_element(By.LINK_TEXT,"My Account").click()
    driver.find_element(By.LINK_TEXT,"Register").click()
    driver.find_element(By.ID,"input-firstname").send_keys("jack")
    driver.find_element(By.ID,"input-lastname").send_keys("Don")
    driver.find_element(By.ID,"input-email").send_keys("jack1@mailinator.com")
    driver.find_element(By.ID,"input-telephone").send_keys("904233324444")
    driver.find_element(By.ID,"input-password").send_keys("jack@2")
    driver.find_element(By.ID,"input-confirm").send_keys("jack@2")
    driver.find_element(By.NAME,"agree").click()
    driver.find_element(By.XPATH,"/html/body/div[2]/div/div/form/div/div/input[2]").click()
    wait.until(EC.visibility_of_element_located((By.XPATH,"/html/body/div[2]/div/div/h1")))
    driver.find_element(By.LINK_TEXT,"Continue").click()
    driver.find_element(By.LINK_TEXT,"Desktops").click()
    item =Select(driver.find_element(By.XPATH,"/html/body/div[1]/nav/div[2]/ul/li[1]/a"))
    item.select_by_visible_text("Mac (1)")
    while True:
        time.sleep(10)
except:
    traceback.print_exc()
finally:
    print("Program is executed")