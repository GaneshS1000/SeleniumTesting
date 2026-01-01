from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"))
driver.get("https://demoqa.com/automation-practice-form")
class Login:
    __stateOption = {'type':By.XPATH,'value':"//div[@id='state']"}
    __stateValue = {'type':By.XPATH,'value':"//div[@class=' css-1uccc91-singleValue'][1]"}
    __cityOption = {'type':By.XPATH,'value':"//div[@id='city'"}
    __cityValue = {'type':By.XPATH,'value':"//div[@class=' css-1uccc91-singleValue'][2]"}
    __submitBtn = {'type':By.XPATH,'value':"//*[id='submit']"}

    def __init__(self,wdriver):
        self.driver = wdriver
        self.wait = WebDriverWait(self.driver,10)
    def selectState(self):
        self.driver.execute_script("scrollIntoView(0,1000)")
        self.wait.until(EC.element_to_be_clickable((self.__stateOption['type'],self.__stateOption['value'])))
        self.driver.find_element(self.__stateOption['type'],self.__stateOption['value']).click()
        self.wait.until(EC.visibility_of_element_located((self.__stateValue['type'],self.__stateValue['value'])))
        self.driver.find_element(self.__stateValue['type'],self.__stateValue['value']).click()

    def selectCity(self):
        self.wait.until(EC.element_to_be_clickable((self.__cityOption['type'], self.__cityOption['value'])))
        self.driver.find_element(self.__cityOption['type'], self.__cityOption['value']).click()
        self.wait.until(EC.visibility_of_element_located((self.__cityValue['type'], self.__cityValue['value'])))
        self.driver.find_element(self.__cityValue['type'], self.__cityValue['value']).click()

    def submitDetails(self):
        self.driver.find_element(self.__submitBtn['type'],self.__submitBtn['value']).click()