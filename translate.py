import traceback

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver import ChromeOptions
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

#options = ChromeOptions()
#options.debugger_address = "127.0.0.1:"+'8888'
driver = webdriver.Chrome(service=Service(executable_path="C:\chrome\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://translate.google.com/")

class CheckTranslation:
     __originalText = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[2]/div[2]/div/c-wiz/span/span/div/textarea"}
     __languageSelector = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[1]/c-wiz/div[5]/button"}
     __searchLanguage = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[2]/c-wiz/div[2]/div/div[2]/input"}
     __translatedText = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[2]/div[2]/c-wiz/div/div[6]/div/div[1]/span[1]/span/span"}

     def __init__(self,driver):
          self.driver = driver


     def sourceText(self,text):
          driver.find_element(self.__originalText['type'],self.__originalText['value']).click()
          driver.find_element(self.__originalText['type'],self.__originalText['value']).send_keys(text)

     def targetLanguage(self,language):
          driver.find_element(self.__languageSelector['type'],self.__languageSelector['value']).click()
          searchLanguage = driver.find_element(self.__searchLanguage['type'],self.__searchLanguage['value'])
          searchLanguage.send_keys(language)
          searchLanguage.send_keys(Keys.RETURN)
          time.sleep(20)
     def TranslatedText(self):
          translated = driver.find_element(self.__translatedText['type'],self.__translatedText['value'])
          translatedOutput = translated.text
          return translatedOutput

     def readFileInput(self):
          file1 = open("C:\\Users\Ganesh S\\PycharmProjects\\Testing\\SeleniumTesting\\hindi.txt", "r",
                       encoding="utf-8")
          fileOutput = file1.read()
          return fileOutput

try:
     C1 = CheckTranslation(driver)
     C1.sourceText("cat")
     C1.targetLanguage("Hindi")
     assert C1.TranslatedText() == C1.readFileInput()
except:
     traceback.print_exc()
