
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.window import WindowTypes

driver = webdriver.Chrome(service=Service(executable_path="C:\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://mockexam2cpsat.agiletestingalliance.org/")
driver.implicitly_wait(10)
class CPSAT:
    __linkedIn = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[1]/a'}
    __twitterLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[2]/a'}
    __faceBookLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[3]/a'}
    __instagramLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[4]/a'}
    __youtubeLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[5]/a'}
    __telegramLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[6]/a'}

    def __init__(self,wdriver):
        self.driver = wdriver

    def scrollToFooter(self):
        self.driver.eexecute_script("window.scrollBy(0,1000)")

    def extractUrls(self):
        linkedin = self.driver.find_element(self.__linkedIn['type'],self.__linkedIn['value']).get_attribute("href")
        print("Linkedin URL:",linkedin)
        twitter = self.driver.find_element(self.__twitterLink['type'],self.__twitterLink['value']).get_attribute("href")
        print("Twitter Link:",twitter)
        facebook = self.driver.find_element(self.__faceBookLink['type'],self.__faceBookLink['value']).get_attribute("href")
        print("Facebook Link:",facebook)
        instagram = self.driver.find_element(self.__instagramLink['type'],self.__instagramLink['value']).get_attribute("href")
        print("Instagram Link:",instagram)
        youtube = self.driver.find_element(self.__youtubeLink['type'],self.__youtubeLink['value']).get_attribute("href")
        print("Youtube Link:",youtube)
        telegram = self.driver.find_element(self.__telegramLink['type'],self.__telegramLink['value']).get_attribute("href")
        print("Telegram Link:",telegram)

    def openLinksInSeperateTab(self):
        linkedin = self.driver.find_element(self.__linkedIn['type'], self.__linkedIn['value']).get_attribute("href")
        self.driver.switchTo().newWindow(WindowTypes.TAB)
        self.driver.get(linkedin)
        linkedinTitle = self.driver.title
        print("Linkin Title :",linkedinTitle)
        twitter = self.driver.find_element(self.__twitterLink['type'], self.__twitterLink['value']).get_attribute("href")
        self.driver.switchTo().newWindow(WindowTypes.TAB)
        self.driver.get(twitter)
        twitterTitle = self.driver.title
        print("Twitter Title :",twitterTitle)
        facebook = self.driver.find_element(self.__faceBookLink['type'], self.__faceBookLink['value']).get_attribute("href")
        self.driver.switchTo().newWindow(WindowTypes.TAB)
        self.driver.get(facebook)
        facebookTitle = self.driver.title
        print("Facebook Title:",facebookTitle)
        instagram = self.driver.find_element(self.__instagramLink['type'], self.__instagramLink['value']).get_attribute("href")
        self.driver.switchTo().newWindow(WindowTypes.TAB)
        self.driver.get(instagram)
        instagramTitle = self.driver.title
        print("Instagram Title:",instagramTitle)
        youtube = self.driver.find_element(self.__youtubeLink['type'], self.__youtubeLink['value']).get_attribute("href")
        self.driver.switchTo().newWindow(WindowTypes.TAB)
        self.driver.get(youtube)
        youtubeTitle = self.driver.title
        print("Youtube Title:",youtubeTitle)
        telegram = self.driver.find_element(self.__telegramLink['type'], self.__telegramLink['value']).get_attribute("href")
        self.driver.switchTo().newWindow(WindowTypes.TAB)
        self.driver.get(telegram)
        telegramTitle = self.driver.title
        print("Telegram Title:",telegramTitle)



