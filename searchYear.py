import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome(service=Service(executable_path=r"C:\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://mockexam2cpsat.agiletestingalliance.org/")
driver.implicitly_wait(10)

class Candidates:
    __closeBtn = {'type':By.XPATH,'value':'//*[@id="elementor-popup-modal-366"]/div/a'}
    __aboutBtn = {'type':By.XPATH,'value':'//*[@id="menu-main-1"]/li[2]/a'}
    __searchTextBox = {'type':By.XPATH,'value':'//*[@id="footable_483"]/thead/tr[1]/th/form/div/div/input'}
    __searchBtn = {'type':By.XPATH,'value':'//*[@id="footable_483"]/thead/tr[1]/th/form/div/div/div/button[1]'}
    __candidateList = {'type':By.XPATH,'value':'//*[@id="footable_483"]/tbody'}
    def __init__(self,wdriver):
        self.driver = wdriver
        self.wait = WebDriverWait(self.driver,10)

    def clickOnCloseBtn(self):
        self.wait.until(EC.presence_of_element_located((self.__closeBtn['type'],self.__closeBtn['value'])))
        self.driver.find_element(self.__closeBtn['type'],self.__closeBtn['value']).click()

    def clickOnAboutLink(self):
        self.wait.until(EC.presence_of_element_located((self.__aboutBtn['type'],self.__aboutBtn['value'])))
        self.driver.find_element(self.__aboutBtn['type'],self.__aboutBtn['value']).click()

    def scrollToBottom(self):
        self.driver.execute_script("window.scrollBy(0,1000)")

    def enterNumber(self,inputValue):
        self.wait.until(EC.element_to_be_clickable((self.__searchTextBox['type'],self.__searchTextBox['value'])))
        searchBox = self.driver.find_element(self.__searchTextBox['type'],self.__searchTextBox['value'])
        searchBox.send_keys(inputValue)

    def clickOnSearchBtn(self):
        self.wait.until(EC.element_to_be_clickable((self.__searchBtn['type'],self.__searchBtn['value'])))
        self.driver.find_element(self.__searchBtn['type'],self.__searchBtn['value']).click()
        time.sleep(5)
    def printCandidates(self):
        table = self.driver.find_element(self.__candidateList['type'],self.__candidateList['value']).text
        return table.split(" ")

    def navigateToHome(self):
        self.driver.get("https://mockexam2cpsat.agiletestingalliance.org/")