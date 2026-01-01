from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\\chromedriver-win64\\chromedriver-win64\\chromedriver.exe"))
driver.get("https://mockexam2cpsat.agiletestingalliance.org/")

class MockExam:
    __linkedIn = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[1]/a'}
    __twitterLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[2]/a'}
    __faceBookLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[3]/a'}
    __instagramLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[4]/a'}
    __youtubeLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[5]/a'}
    __telegramLink = {'type':By.XPATH,'value':'/html/body/div[2]/div/footer/div/div/div/section/div/div[2]/div/div[2]/div/div/span[6]/a'}

    def __init__(self,wdriver):
        self.driver = wdriver

    def scrollDownToFooter(self):
        self.driver.execute_script("window.scrollBy(0,1000)")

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
        self.driver.switchTo().newWindow(WindowType.TAB)