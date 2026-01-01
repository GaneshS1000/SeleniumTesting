import time
import traceback

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\chrome\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://translate.google.com/")
#driver.implicitly_wait(10)

class ReverseTranslation:
    __selectSourceLanguage = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[1]/c-wiz/div[2]/button"}
    __searchSourceLanguage = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[2]/c-wiz/div[1]/div/div[2]/input"}
    __sourceLanguageInput = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[2]/div[2]/div/c-wiz/span/span/div/textarea"}
    __selectTargetLanguage = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[1]/c-wiz/div[5]/button/div[3]"}
    __searchTargetLanguage = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[2]/c-wiz/div[2]/div/div[2]/input"}
    __translatedText = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[2]/div[2]/c-wiz/div/div[6]/div/div[1]/span[1]/span/span"}
    __listbox = {'type':By.XPATH,'value':"//*[@id='yDmH0d']/c-wiz/div/div[2]/c-wiz/div[2]/c-wiz/div[1]/div[1]/c-wiz/div[2]/c-wiz/div[1]/div/div[3]"}
    def __init__(self,driver):
        self.driver = driver

    def sourceLanguage(self):
        wait = WebDriverWait(driver,20)

        searchSourceLanguage = driver.find_element(self.__searchSourceLanguage['type'],self.__selectSourceLanguage['value'])
        searchSourceLanguage.click()
        time.sleep(5)
        #wait.until(EC.visibility_of_element_located((self.__listbox['type'],self.__listbox['value'])))
        #searchSourceLanguage.click()
        #print(searchSourceLanguage)
        #driver.execute_script("arguments[0].scrollIntoView();",searchSourceLanguage)

        searchSourceLanguage.send_keys("Hindi")
        #wait.until(EC.visibility_of_element_located((self.__searchSourceLanguage['type'],self.__selectSourceLanguage['value'])))
        searchSourceLanguage.send_keys(Keys.RETURN)
        time.sleep(2)

    def targetLanguage(self):
        #wait = WebDriverWait(driver,10)
        #driver.find_element(self.__searchTargetLanguage['type'],self.__searchTargetLanguage['value']).click()
        searchTargetLanguage = driver.find_element(self.__searchTargetLanguage['type'],self.__searchTargetLanguage['value'])
        searchTargetLanguage.click()
        time.sleep(5)
        driver.execute_script("arguments[0].scrollIntoView();",searchTargetLanguage)
        searchTargetLanguage.send_keys("English")
        #wait.until(EC.visibility_of_element_located((self.__searchTargetLanguage['type'],self.__searchTargetLanguage['value'])))
        searchTargetLanguage.send_keys(Keys.RETURN)
        time.sleep(2)

    def sourceText(self,text):
        driver.find_element(self.__sourceLanguageInput['type'],self.__sourceLanguageInput['value']).click()
        driver.find_element(self.__sourceLanguageInput['type'],self.__sourceLanguageInput['value']).send_keys(text)

    def translatedText(self):
        wait = WebDriverWait(driver,10)
        wait.until(EC.visibility_of_element_located((self.__translatedText['type'],self.__translatedText['value'])))
        translated = driver.find_element(self.__translatedText['type'],self.__translatedText['value'])
        translatedOutput = translated.text
        return translatedOutput

try:
    R1 = ReverseTranslation(driver)
    R1.sourceLanguage()
    R1.sourceText("कुत्ता")
    #R1.targetLanguage()
    targetOutput = "Dog"
    output = R1.translatedText()
    if output == targetOutput:
        assert True
except:
    traceback.print_exc()
    while True:
        time.sleep(20)

