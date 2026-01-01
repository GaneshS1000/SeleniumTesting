import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.color import Color

driver = webdriver.Chrome(service=Service(executable_path=r"C:\chromedriver-win64\chromedriver-win64\chromedriver.exe"))
driver.get("https://mockexam1cpsat.agiletestingalliance.org/")
driver.maximize_window()
driver.implicitly_wait(10)

class Paragraph:
    __closeBtn = {'type':By.XPATH,'value':'//*[@id="elementor-popup-modal-341"]/div/a'}
    __hamburgerMenu = {'type':By.XPATH,'value':'//*[@id="menu-primary-spacious"]/li[1]/a'}
    __challenge1 = {'type':By.XPATH,'value':'//*[@id="menu-item-207"]/a'}
    __closeBtn2 = {'type':By.XPATH,'value':'//*[@id="elementor-popup-modal-298"]/div/a'}
    __para1 = {'type': By.XPATH, 'value': '//*[@id="para1-tamil"]'}
    __para1PlusSign = {'type':By.XPATH,'value':'//*[@id="para1-tamil"]/span[1]/i'}
    __para1Content = {'type':By.XPATH,'value':'//*[@id="elementor-tab-content-2171"]'}
    __para1Collapser = {'type':By.XPATH,'value':'//*[@id="para1-tamil"]/i'}
    __para2 = {'type':By.XPATH,'value':'//*[@id="para2-hindi"]'}
    __para2PlusSign = {'type':By.XPATH,'value':'//*[@id="para2-hindi"]/span[1]/i'}
    __para2Content = {'type':By.XPATH,'value':'//*[@id="elementor-tab-content-2172"]'}
    __para2Collapser = {'type':By.XPATH,'value':'//*[@id="para2-hindi"]/i'}
    __para3 = {'type':By.XPATH,'value':'//*[@id="para3-kannada"]'}
    __para3PlusSign = {'type':By.XPATH,'value':'//*[@id="para3-kannada"]/span[1]/i'}
    __para3Content = {'type':By.XPATH,'value':'//*[@id="elementor-tab-content-2173"]'}
    __para3Collapser = {'type':By.XPATH,'value':'//*[@id="para3-kannada"]/i'}
    __para4 = {'type':By.XPATH,'value':'//*[@id="para-4-gujarati"]'}
    __para4PlusSign = {'type':By.XPATH,'value':'//*[@id="para-4-gujarati"]/span[1]/i'}
    __para4Content = {'type':By.XPATH,'value':'//*[@id="elementor-tab-content-2174"]'}
    __para4Collapser = {'type':By.XPATH,'value':'//*[@id="para-4-gujarati"]/i'}
    __para5 = {'type':By.XPATH,'value':'//*[@id="para-5-french"]'}
    __para5PlusSign = {'type':By.XPATH,'value':'//*[@id="para-5-french"]/span[1]/i'}
    __para5Content = {'type':By.XPATH,'value':'//*[@id="elementor-tab-content-2175"]'}
    __para5Collapser = {'type':By.XPATH,'value':'//*[@id="para-5-french"]/i'}
    __challenge2 = {'type':By.XPATH,'value':'//*[@id="menu-item-208"]/a'}
    __speaker1 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[1]/div/div[1]/div/div[2]/div/h6/a'}
    __speaker2 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[1]/div/div[2]/div/div[2]/div/h6/a'}
    __speaker3 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[1]/div/div[3]/div/div[2]/div/h6/a'}
    __speaker4 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[1]/div/div[4]/div/div[2]/div/h6/a'}
    __speaker5 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[1]/div/div[5]/div/div[2]/div/h6/a'}
    __speaker6 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[2]/div/div[1]/div/div[2]/div/h6/a'}
    __speaker7 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[2]/div/div[2]/div/div[2]/div/h6/a'}
    __speaker8 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[2]/div/div[3]/div/div[2]/div/h6/a'}
    __speaker9 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[2]/div/div[4]/div/div[2]/div/h6/a'}
    __speaker10 = {'type':By.XPATH,'value':'//*[@id="post-177"]/div/div/div/section[2]/div/div[5]/div/div[2]/div/h6/a'}
    __carousalTweet = {'type':By.XPATH,'value':'//*[@id="post-226"]/div/div/div/section[1]/div/div/div/div/div/h2'}
    __challenge4 = {'type':By.XPATH,'value':'//*[@id="menu-item-236"]/a'}
    def __init__(self,wdriver):
        self.driver = wdriver
        self.wait = WebDriverWait(self.driver,10)
    def clickOnCloseBtn(self):
        self.wait.until(EC.presence_of_element_located((self.__closeBtn['type'],self.__closeBtn['value'])))
        self.driver.find_element(self.__closeBtn['type'],self.__closeBtn['value']).click()

    def clickOnHamburgerMenu(self):
        self.wait.until(EC.element_to_be_clickable((self.__hamburgerMenu['type'],self.__hamburgerMenu['value'])))
        self.driver.find_element(self.__hamburgerMenu['type'],self.__hamburgerMenu['value']).click()

    def selectChallenge1(self):
        self.wait.until(EC.element_to_be_clickable((self.__challenge1['type'],self.__challenge1['value'])))
        self.driver.find_element(self.__challenge1['type'],self.__challenge1['value']).click()

    def clickOnSecondCloseBtn(self):
        self.wait.until(EC.presence_of_element_located((self.__closeBtn2['type'],self.__closeBtn2['value'])))
        self.driver.find_element(self.__closeBtn2['type'],self.__closeBtn2['value']).click()
        time.sleep(4)

    def scrollToPara(self):
        self.driver.execute_script("window.scrollBy(0,2000)")
        time.sleep(4)

    def para1(self):
        para1 = self.driver.find_element(self.__para1['type'], self.__para1['value'])
        #self.driver.execute_script("arguments[0].scrollIntoView();",para1)
        para1Colorbefore = para1.value_of_css_property("background-image")
        print("Color of the element before expansion:",para1Colorbefore)
        self.wait.until(EC.element_to_be_clickable((self.__para1PlusSign['type'],self.__para1PlusSign['value'])))
        self.driver.find_element(self.__para1PlusSign['type'],self.__para1PlusSign['value']).click()
        para1Colorafter = para1.value_of_css_property("background-image")
        print("Color of the element after expansion",para1Colorafter)
        self.wait.until(EC.presence_of_element_located((self.__para1Content['type'],self.__para1Content['value'])))
        para1content = self.driver.find_element(self.__para1Content['type'],self.__para1Content['value'])
        print(para1content.text)
        #input("Press Enter To Continue with para1:")
        time.sleep(4)
        para1content.screenshot("para1.png")
        assert para1Colorbefore!=para1Colorafter


    def para2(self):
        para2 = self.driver.find_element(self.__para2['type'],self.__para2['value'])
        para2Colorbefore = para2.value_of_css_property("background-image")
        print("Color of the element before expansion:", para2Colorbefore)
        self.wait.until(EC.element_to_be_clickable((self.__para2PlusSign['type'], self.__para2PlusSign['value'])))
        self.driver.find_element(self.__para2PlusSign['type'], self.__para2PlusSign['value']).click()
        para2Colorafter = para2.value_of_css_property("background-image")
        print("Color of the element after expansion", para2Colorafter)
        self.wait.until(EC.presence_of_element_located((self.__para2Content['type'], self.__para2Content['value'])))
        para2content = self.driver.find_element(self.__para2Content['type'], self.__para2Content['value'])
        print(para2content.text)
        #input("Press Enter to Continue with Para2")
        time.sleep(4)
        para2content.screenshot("para2.png")
        assert para2Colorbefore != para2Colorafter

    def para3(self):
        para3 = self.driver.find_element(self.__para3['type'], self.__para3['value'])
        para3Colorbefore = para3.value_of_css_property("background-image")
        print("Color of the element before expansion:", para3Colorbefore)
        self.wait.until(EC.element_to_be_clickable((self.__para3PlusSign['type'], self.__para3PlusSign['value'])))
        self.driver.find_element(self.__para3PlusSign['type'], self.__para3PlusSign['value']).click()
        para3Colorafter = para3.value_of_css_property("background-image")
        print("Color of the element after expansion", para3Colorafter)
        self.wait.until(EC.presence_of_element_located((self.__para3Content['type'], self.__para3Content['value'])))
        para3content = self.driver.find_element(self.__para3Content['type'], self.__para3Content['value'])
        print(para3content.text)
        time.sleep(4)
        #input("Press to Continue with Para3")
        para3content.screenshot("para3.png")
        assert para3Colorbefore != para3Colorafter

    def para4(self):
        para4 = self.driver.find_element(self.__para4['type'], self.__para4['value'])
        para4Colorbefore = para4.value_of_css_property("background-image")
        print("Color of the element before expansion:", para4Colorbefore)
        self.wait.until(EC.element_to_be_clickable((self.__para4PlusSign['type'], self.__para4PlusSign['value'])))
        self.driver.find_element(self.__para4PlusSign['type'], self.__para4PlusSign['value']).click()
        para4Colorafter = para4.value_of_css_property("background-image")
        print("Color of the element after expansion", para4Colorafter)
        self.wait.until(EC.presence_of_element_located((self.__para4Content['type'], self.__para4Content['value'])))
        para4content = self.driver.find_element(self.__para4Content['type'], self.__para4Content['value'])
        print(para4content.text)
        time.sleep(4)
        #input("Press Enter to Continue with Para4")
        para4content.screenshot("para4.png")
        assert para4Colorbefore != para4Colorafter

    def para5(self):
        para5 = self.driver.find_element(self.__para5['type'], self.__para5['value'])
        para5Colorbefore = para5.value_of_css_property("background-image")
        print("Color of the element before expansion:", para5Colorbefore)
        self.wait.until(EC.element_to_be_clickable((self.__para5PlusSign['type'], self.__para5PlusSign['value'])))
        self.driver.find_element(self.__para5PlusSign['type'], self.__para5PlusSign['value']).click()
        para5Colorafter = para5.value_of_css_property("background-image")
        print("Color of the element after expansion", para5Colorafter)
        self.wait.until(EC.presence_of_element_located((self.__para5Content['type'], self.__para5Content['value'])))
        para5content = self.driver.find_element(self.__para5Content['type'], self.__para5Content['value'])
        print(para5content.text)
        time.sleep(4)
        #input("Press Enter to continue with para5:")
        para5content.screenshot("para5.png")
        assert para5Colorbefore != para5Colorafter


    def scrollToTop(self):
        time.sleep(4)
        self.driver.execute_script("window.scrollBy(0,-2000)")
        time.sleep(4)
    def navigateToChallenge2(self):
        self.wait.until(EC.element_to_be_clickable((self.__hamburgerMenu['type'], self.__hamburgerMenu['value'])))
        self.driver.find_element(self.__hamburgerMenu['type'], self.__hamburgerMenu['value']).click()
        self.driver.find_element(self.__challenge2['type'],self.__challenge2['value']).click()

    def scrollToBottom(self):
        self.driver.execute_script("window.scrollBy(0,1000)")
        time.sleep(2)
    def fetchNamesofSpeakers(self):
        speaker1 = self.driver.find_element(self.__speaker1['type'],self.__speaker1['value']).text
        print("Speaker1:",speaker1)
        speaker2 = self.driver.find_element(self.__speaker2['type'],self.__speaker2['value']).text
        print("Speaker2:",speaker2)
        speaker3 = self.driver.find_element(self.__speaker3['type'],self.__speaker3['value']).text
        print("Speaker3:",speaker3)
        speaker4 = self.driver.find_element(self.__speaker4['type'],self.__speaker4['value']).text
        print("Speaker4:",speaker4)
        speaker5 = self.driver.find_element(self.__speaker5['type'],self.__speaker5['value']).text
        print("Speaker5:",speaker5)
        speaker6 = self.driver.find_element(self.__speaker6['type'],self.__speaker6['value']).text
        print("Speaker6:",speaker6)
        speaker7 = self.driver.find_element(self.__speaker7['type'],self.__speaker7['value']).text
        print("Speaker7:",speaker7)
        speaker8 = self.driver.find_element(self.__speaker8['type'],self.__speaker8['value']).text
        print("Speaker8:",speaker8)
        speaker9 = self.driver.find_element(self.__speaker9['type'],self.__speaker9['value']).text
        print("Speaker9:",speaker9)
        speaker10 = self.driver.find_element(self.__speaker10['type'],self.__speaker10['value']).text
        print("Speaker10:",speaker10)
        time.sleep(4)

    def navigateToChallenge4(self):
        self.wait.until(EC.element_to_be_clickable((self.__hamburgerMenu['type'], self.__hamburgerMenu['value'])))
        self.driver.find_element(self.__hamburgerMenu['type'], self.__hamburgerMenu['value']).click()
        self.driver.find_element(self.__challenge4['type'], self.__challenge4['value']).click()
    def captureTweet(self):
        tweet = self.driver.find_element(self.__carousalTweet['type'],self.__carousalTweet['value']).text
        print("The Tweet:",tweet)
