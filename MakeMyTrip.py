from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
options = Options()
options.debugger_address = "localhost:9222"
print(vars(options))
driver = webdriver.Chrome(service=Service(executable_path="C:\Program Files\Google\Chrome\Application\chromedriver.exe"))
#driver = webdriver.Chrome(options=options)
driver.get("https://www.makemytrip.com/")
enter = input("Press Enter to continue:")
wait = WebDriverWait(driver,10)
wait.until(EC.element_to_be_clickable((By.XPATH,"//*[@class='headerIcons makeFlex hrtlCenter column'][1]")))
driver.find_element(By.XPATH,"//*[@class='headerIcons makeFlex hrtlCenter column'][1]").click()
driver.find_element(By.XPATH,'//*[@id="SW"]/div[1]/div[2]/div/div/nav/ul/li[2]/span/a').click()
print("Before Clicking on City")
wait.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="city"]')))
driver.find_element(By.XPATH,'//*[@id="city"]').click()
print("After Clicking on City")
print("Before entering city name")
wait.until(EC.presence_of_element_located((By.XPATH,'//*[@id="top-banner"]/div[2]/div/div[1]/div[2]/div/div[1]/div[1]/div[1]/div/div/div/div[1]/input')))
driver.find_element(By.XPATH,'//*[@id="top-banner"]/div[2]/div/div[1]/div[2]/div/div[1]/div[1]/div[1]/div/div/div/div[1]/input').send_keys("goa")
print("after entering city name")
print("Before selecting the city")
driver.find_element(By.XPATH,'//*[@data-section-index="0"]').click()
print("After selecting the city")
wait.until(EC.element_to_be_clickable((By.XPATH,'//*[@class="DayPicker-Day DayPicker-Day--start DayPicker-Day--selected DayPicker-Day--disabled"]')))
driver.find_element(By.XPATH,'//*[@class="DayPicker-Day DayPicker-Day--start DayPicker-Day--selected DayPicker-Day--disabled"]').click()
driver.find_element(By.XPATH,'//div[@aria-label="Thu May 29 2025"]').click()
wait.until(EC.element_to_be_clickable((By.XPATH,'//button[@class="primaryBtn btnApplyNew pushRight capText"]')))
driver.find_element(By.XPATH,'//button[@class="primaryBtn btnApplyNew pushRight capText"]').click()
driver.implicitly_wait(20)
'''class MakeMyTrip:
    __loginBtn = {'type':By.XPATH,'value':"//li[@class='makeFlex hrtlCenter font10 makeRelative lhUser userLoggedOut']"}
    __socialIframe = {'type':By.XPATH,'value':'//iframe[@id="gsi_104346_514234"]'}
    __socialSignin = {'type':By.XPATH,'value':'//*[@id="container"]/div/div[2]/div'}
    __emailId = {'type':By.XPATH,'value':'//input[@id="identifierId"]'}
    __nextBtn = {'type':By.XPATH,'value':'//span'}'''