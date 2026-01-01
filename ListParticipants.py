import time
import traceback

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

myOptions = webdriver.ChromeOptions()
#myOptions.add_argument('--headless')
myOptions.add_argument('user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36')
myOptions.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
print(vars(myOptions))
driver = webdriver.Chrome(options=myOptions)
print(driver.get_window_size())
#driver.set_window_size(1024, 600)
driver.maximize_window()
print(driver.get_window_size())
driver.get("https://mockexam1cpsat.agiletestingalliance.org/")
#driver.implicitly_wait(30)
#driver = webdriver.Chrome(service=Service(executable_path="C:\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"))
#driver.get("https://mockexam1cpsat.agiletestingalliance.org/")

class Participants:
    __closeBtn = {'type': By.XPATH, 'value': '//*[@id="elementor-popup-modal-341"]/div/a'}
    __primaryMenu = {'type':By.XPATH,'value':'//*[@id="menu-primary-spacious"]/li[1]/a'}
    __listOfParticipants = {'type':By.XPATH,'value':"//*[@id='menu-item-163']/a"}
    __participantHeading = {'type':By.XPATH,'value':'//*[@class="entry-header"]/h1'}
    __searchParticipant = {'type': By.XPATH,'value': '/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/thead/tr[1]/th/form/div/div/input'}
    __searchButton = {'type': By.XPATH, 'value': '//*[@class="input-group-btn"]/button[1]'}
    __participantDetails = {'type':By.XPATH,'value':'/html/body/div[2]/div/div/main/article/div/div/div/section/div/div/div/div/div/div/table/tbody'}
    def __init__(self,wdriver):
        self.driver = wdriver
        self.wait = WebDriverWait(self.driver,30)

    def clickOnCloseBtn(self):
        self.wait.until(EC.element_to_be_clickable((self.__closeBtn['type'],self.__closeBtn['value'])))
        self.driver.find_element(self.__closeBtn['type'],self.__closeBtn['value']).click()

    def clickOnPrimaryMenu(self):
        self.wait.until(EC.visibility_of_element_located((self.__primaryMenu['type'],self.__primaryMenu['value'])))
        self.driver.find_element(self.__primaryMenu['type'],self.__primaryMenu['value']).click()

    def clickOnListOfParticipants(self):
        self.wait.until(EC.element_to_be_clickable((self.__listOfParticipants['type'],self.__listOfParticipants['value'])))
        desiredMenuItem = self.driver.find_element(self.__listOfParticipants['type'],self.__listOfParticipants['value'])
        #jscriptStr = "return document.getElementByXpath(\""+self.__listOfParticipants['value']+"\")"
        #print(jscriptStr)
        #desiredMenuItem = self.driver.execute_script(jscriptStr)
        self.driver.execute_script("arguments[0].click();",desiredMenuItem)
        #time.sleep(5)
        #desiredMenuItem = self.driver.find_element(self.__listOfParticipants['type'], self.__listOfParticipants['value'])
        #desiredMenuItem.click()
        #self.driver.find_element(self.__listOfParticipants['type'],self.__listOfParticipants['value']).click()

    def scrollDownToParticipants(self):
        self.driver.execute_script("window.scrollBy(0,1000)")

    def enterTheParticipantName(self,participantName):
        self.wait.until(EC.element_to_be_clickable((self.__searchParticipant['type'],self.__searchParticipant['value'])))
        searchParticipant = self.driver.find_element(self.__searchParticipant['type'],self.__searchParticipant['value'])
        #self.driver.execute_script("arguments[0].sendKeys("+participantName+");",searchParticipant)
        #print(participantName)
        print("arguments[0].value='"+f"{participantName}"+"'")
        self.driver.execute_script("arguments[0].value='"+f"{participantName}"+"'",searchParticipant)
    def searchForParticipant(self):
        self.wait.until(EC.element_to_be_clickable((self.__searchButton['type'],self.__searchButton['value'])))
        dynElement = self.driver.find_element(self.__searchButton['type'],self.__searchButton['value'])
        self.driver.execute_script("arguments[0].click()", dynElement)
        time.sleep(10)
    def getParticipantDetails(self):
        participantDet = ""
        listofFilteredParticipants = []
        listofFilteredParticipants = self.driver.find_element(self.__participantDetails['type'],self.__participantDetails['value']).text
        #print(elem.text)
        #for subElem in elem:
        #    listofFilteredParticipants.append(self.driver.execute_script("return arguments[0].value",subElem))
        #print(listofFilteredParticipants)
        for participant in listofFilteredParticipants:
            participantDet = participantDet + participant
        for detail in participantDet.split(","):
            print(detail)
'''
try:
    P1 = Participants(driver)
    P1.clickOnCloseBtn()
    P1.clickOnPrimaryMenu()
    P1.clickOnListOfParticipants()
    P1.scrollDownToParticipants()
    P1.enterTheParticipantName("Ka")
    P1.searchForParticipant()
    P1.getParticipantDetails()
except:
    traceback.print_exc()'''