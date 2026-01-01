import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


driver = webdriver.Chrome(service=Service(executable_path=r"C:\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://mockexam1cpsat.agiletestingalliance.org/")

class Participants:
    __closeBtn = {'type':By.XPATH,'value':'//*[@id="elementor-popup-modal-341"]/div/a'}
    __hamburgerMenu = {'type':By.XPATH,'value':'//*[@id="menu-primary-spacious"]/li[1]/a'}
    __participantsMenu = {'type':By.XPATH,'value':'//*[@id="menu-item-163"]/a'}
    __searchParticipants = {'type':By.XPATH,'value':'//*[@id="footable_350"]/thead/tr[1]/th/form/div/div/input'}
    __searchBtn = {'type':By.XPATH,'value':'//*[@id="footable_350"]/thead/tr[1]/th/form/div/div/div/button[1]'}
    __participantDetails = {'type':By.XPATH,'value':'/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/tbody'}
    def __init__(self,wdriver):
        self.driver = wdriver
        self.wait = WebDriverWait(self.driver,10)
    def clickOnCloseBtn(self):
        self.wait.until(EC.presence_of_element_located((self.__closeBtn['type'],self.__closeBtn['value'])))
        self.driver.find_element(self.__closeBtn['type'],self.__closeBtn['value']).click()

    def clickOnHamburgerMenu(self):
        self.driver.find_element(self.__hamburgerMenu['type'],self.__hamburgerMenu['value']).click()

    def clickOnParticipantMenu(self):
        self.wait.until(EC.presence_of_element_located((self.__participantsMenu['type'],self.__participantsMenu['value'])))
        self.driver.find_element(self.__participantsMenu['type'],self.__participantsMenu['value']).click()

    def scrollDownToParticipants(self):
        self.driver.execute_script("window.scrollBy(0,1000);")

    def enterTheParticipantName(self,participantName):
        self.wait.until(EC.element_to_be_clickable((self.__searchParticipants['type'],self.__searchParticipants['value'])))
        self.driver.find_element(self.__searchParticipants['type'],self.__searchParticipants['value']).send_keys(participantName)
        time.sleep(10)

    def getParticipantDetails(self):
        participantDet = ""
        listofFilteredParticipants = []
        listofFilteredParticipants = self.driver.find_element(self.__participantDetails['type'],self.__participantDetails['value']).text
        for participant in listofFilteredParticipants:
            participantDet = participantDet + participant
        for detail in participantDet.split(","):
            #print(detail)
            if detail in listofFilteredParticipants:
                file1 = open("passedData.csv","w")
                dataOutput = file1.writelines(detail)
                print(dataOutput)
                file1.close()




