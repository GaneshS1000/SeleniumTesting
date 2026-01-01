import time
import traceback

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe",log_output=r"C:\Users\Ganesh S\PycharmProjects\Testing\SeleniumTesting\logfiles\agile.log"))
driver.get("https://mockexam1cpsat.agiletestingalliance.org/")

class MockExam:
    __closeBtn = {'type':By.XPATH,'value':'//*[@id="elementor-popup-modal-341"]/div/a'}
    __primaryMenu = {'type':By.XPATH,'value':'//*[@id="menu-primary-spacious"]/li[1]/a'}
    __listOfParticipants = {'type':By.XPATH,'value':'//*[@id="menu-item-163"]/a'}
    __participantHeading = {'type':By.XPATH,'value':'//*[@id="post-151"]/div/header/h1'}
    __searchParticipant = {'type':By.XPATH,'value':'/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/thead/tr[1]/th/form/div/div/input'}
    __searchButton = {'type':By.XPATH,'value':'//*[@id="footable_350"]/thead/tr[1]/th/form/div/div/div/button[1]'}
    __participantName = {'type':By.XPATH,'value':'/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/tbody/tr/td[2]'}
    __participantDesignation = {'type':By.XPATH,'value':'/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/tbody/tr/td[3]'}
    __participantCompany = {'type':By.XPATH,'value':'/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/tbody/tr/td[4]'}
    def __init__(self,wdriver):
        self.driver = wdriver

    def clickOnCloseBtn(self):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.presence_of_element_located((self.__closeBtn['type'],self.__closeBtn['value'])))
        self.driver.find_element(self.__closeBtn['type'],self.__closeBtn['value']).click()

    def clickOnPrimaryMenu(self):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.presence_of_element_located((self.__primaryMenu['type'],self.__primaryMenu['value'])))
        self.driver.find_element(self.__primaryMenu['type'],self.__primaryMenu['value']).click()


    def clickOnListOfParticipants(self):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.presence_of_element_located((self.__listOfParticipants['type'],self.__listOfParticipants['value'])))
        self.driver.find_element(self.__listOfParticipants['type'],self.__listOfParticipants['value']).click()

    def scrollDownToListOfParticipants(self):
        self.driver.execute_script("window.scrollBy(0,1000)")


    def enterTheParticipantName(self,participantName):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.element_to_be_clickable((self.__searchParticipant['type'],self.__searchParticipant['value'])))
        self.driver.find_element(self.__searchParticipant['type'],self.__searchParticipant['value']).send_keys(participantName)

    def searchForTheParticipant(self):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.element_to_be_clickable((self.__searchButton['type'],self.__searchButton['value'])))
        self.driver.find_element(self.__searchButton['type'],self.__searchButton['value']).click()
        time.sleep(4)

    def getParticipantDetails(self):
        name = self.driver.find_element(self.__participantName['type'],self.__participantName['value']).text
        designation = self.driver.find_element(self.__participantDesignation['type'],self.__participantDesignation['value']).text
        company = self.driver.find_element(self.__participantCompany['type'],self.__participantCompany['value']).text
        participantDetails = {
            "ParticipantName" : name,
            "ParticipantDesignation" : designation,
            "ParticipantCompany" : company
        }
        print(participantDetails)
        return participantDetails

