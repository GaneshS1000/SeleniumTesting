from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome(service=Service(executable_path="C:\Program Files\Google\Chrome\Application\chromedriver.exe"))
driver.get("https://demo.automationtesting.in/Windows.html")
wait = WebDriverWait(driver,10)
wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div/div/div[1]/ul/li[2]/a')))
driver.find_element(By.XPATH,'/html/body/div[1]/div/div/div/div[1]/ul/li[2]/a').click()
wait.until(EC.element_to_be_clickable((By.XPATH,'//*[@id="Seperate"]/button')))
driver.find_element(By.XPATH,'//*[@id="Seperate"]/button').click()
main_window = driver.current_window_handle
print("Main Window:",main_window)
all_windows = driver.window_handles
for window in all_windows:
    if window!=main_window:
        driver.switch_to.window(window)
print("Current Window :",driver.current_window_handle)
