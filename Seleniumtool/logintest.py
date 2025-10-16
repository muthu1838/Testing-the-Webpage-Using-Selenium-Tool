from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.action_chains import ActionChains
import time
from webdriver_manager.drivers.chrome import ChromeDriver

chrome_options = Options()
chrome_options.add_argument("--start-minimized")
chrome_options.add_argument("--able-gpu")
service = Service()
driver = webdriver.Chrome(service=service, options=chrome_options)
driver.get('http://localhost/tourism/admin')
username_field = driver.find_element(By.XPATH, '//*[@id="username"]')
password_field = driver.find_element(By.XPATH, '//*[@id="password"]')
username_field.send_keys('Muthu')
password_field.send_keys('admin123')
login_button = driver.find_element(By.XPATH, '//*[@id="login-button"]')
login_button.click()
time.sleep(20)
try:
    print("Login successful!")
except Exception as e:
    print("Login failed. Error:", e)
driver.quit()
