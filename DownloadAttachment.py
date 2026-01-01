import traceback

from selenium import webdriver
from selenium.webdriver import ChromeOptions
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options
options = ChromeOptions()
options.debugger_address = "127.0.0.1:"+'8888'
driver = webdriver.Chrome(service=Service(executable_path="C:\chrome\chromedriver-win64\chromedriver-win64\chromedriver.exe"),options=options)
driver.get("https://mail.google.com/mail/")
file1 = open("C:\\Users\\Ganesh S\\PycharmProjects\\Testing\\csvfiles\\emailinfo.ini","r")
data = {}
keys = []
values = []
for x in file1:
    inf = x.strip("\n").split("=")
    print(inf)
    if inf[0]!="":
        data.update({inf[0]:inf[1]})
print(data)
class Gmail:
    __userMail = {'type':By.XPATH,'value':"//*[@id='identifierId']"}
    __userPassword = {'type':By.XPATH,'value':"//*[@id='password']/div[1]/div/div[1]/input"}
    __nextBtn = {'type':By.XPATH,'value':"//*[@id='passwordNext']/div/button"}
    __compose = {'type':By.XPATH,'value':"/html/body/div[7]/div[3]/div/div[2]/div[1]/div[1]/div/div"}
    __toEmail = {'type':By.XPATH,'value':"/html/body/div[27]/div/div/div/div[1]/div[2]/div[1]/div[1]/div/div/div/div[3]/div/div/div[4]/table/tbody/tr/td[2]/form/div[1]/table/tbody/tr[1]/td[2]/div/div/div[1]/div/div[3]/div/div/div/div/div/input"}
    __subject = {'type':By.XPATH,'value':"/html/body/div[27]/div/div/div/div[1]/div[2]/div[1]/div[1]/div/div/div/div[3]/div/div/div[4]/table/tbody/tr/td[2]/form/div[3]/input"}
    __messageBody = {'type':By.XPATH,'value':"//*[@id=':r8']"}
    __sendBtn = {'type':By.XPATH,'value':"/html/body/div[27]/div/div/div/div[1]/div[2]/div[1]/div[1]/div/div/div/div[3]/div/div/div[4]/table/tbody/tr/td[2]/table/tbody/tr[2]/td/div/div/div[4]/table/tbody/tr/td[1]/div/div[2]/div[1]"}
    __uploadFile = {'type':By.XPATH,'value':"/html/body/div[27]/div/div/div/div[1]/div[2]/div[1]/div[1]/div/div/div/div[3]/div/div/div[4]/table/tbody/tr/td[2]/table/tbody/tr[2]/td/div/div/div[4]/table/tbody/tr/td[4]/div/div[1]/div/div/div"}
    __uploadPath = {'type':By.XPATH,'value':"/html/body/div[27]/div/div/div/div[1]/div[2]/div[1]/div[1]/div/div/div/div[3]/div/div/div[4]/table/tbody/tr/td[2]/table/tbody/tr[2]/td/div/div/div[4]/table/tbody/tr/td[4]/div/input"}
    __mail = {'type':By.XPATH,'value':"//*[@id=':wj']/span/span"}
    __attachment = {'type':By.XPATH,'value':"/html/body/div[7]/div[3]/div/div[2]/div[2]/div/div/div/div[2]/div/div[1]/div/div[2]/div/div[2]/div[2]/div/div[3]/div/div/div/div/div/div[1]/div[2]/div[3]/div[4]/div[4]/span/div/span[1]/button"}
    def __init__(self,driver):
        self.driver = driver


    def selectCompose(self):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.element_to_be_clickable((self.__compose['type'],self.__compose['value'])))
        self.driver.find_element(self.__compose['type'],self.__compose['value']).click()


    def composeMail(self,email,subject,messagebody):
        wait = WebDriverWait(self.driver, 10)
        wait.until(EC.visibility_of_element_located((self.__toEmail['type'],self.__toEmail['value'])))
        self.driver.find_element(self.__toEmail['type'],self.__toEmail['value']).send_keys(email)
        self.driver.find_element(self.__subject['type'],self.__subject['value']).send_keys(subject)
        self.driver.find_element(self.__messageBody['type'],self.__messageBody['value']).send_keys(messagebody)
        wait.until(EC.visibility_of_element_located((self.__uploadFile['type'],self.__uploadFile['value'])))
        #self.driver.find_element(self.__uploadFile['type'],self.__uploadFile['value']).click()
        uploadFileElement = self.driver.find_element(self.__uploadPath['type'],self.__uploadPath['value'])
        uploadFileElement.send_keys(r"C:\\Users\\Ganesh S\\PycharmProjects\\Testing\\csvfiles\\testlines")
        wait.until(EC.element_to_be_clickable((self.__sendBtn['type'],self.__sendBtn['value'])))
        self.driver.find_element(self.__sendBtn['type'],self.__sendBtn['value']).click()

    def downloadAttachment(self):
        wait = WebDriverWait(self.driver,10)
        wait.until(EC.visibility_of_element_located((self.__mail['type'],self.__mail['value'])))
        self.driver.find_element(self.__mail['type'],self.__mail['value']).click()
        attachment = self.driver.find_element(self.__attachment['type'],self.__attachment['value'])
        wait = WebDriverWait(self.driver,10)
        action = ActionChains(self.driver)
        wait.until(EC.visibility_of_element_located((self.__attachment['type'], self.__attachment['value'])))
        action.move_to_element(attachment).click().perform()
try:
    G1 = Gmail(driver)
    G1.selectCompose()
    file2 = open(data["messagebody"],"r")
    messageBody = file2.read()
    print(messageBody)
    G1.composeMail(data["toemail"],data["subject"],messageBody)
    G1.downloadAttachment()
except TimeoutError:
    print("Time Out Exception")
except:
    traceback.print_exc()



