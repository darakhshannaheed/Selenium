from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://opensource-demo.orangehrmlive.com/")
WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

username = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.NAME, "username")))
password =  WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.NAME, "password")))
username.send_keys("Admin")
time.sleep(1)

password.send_keys("admin123")
time.sleep(1)


login_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
login_btn.click()
time.sleep(1)

WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
profile= WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[@class= 'oxd-userdropdown-tab']"))
)
time.sleep(2)

profile.click()
time.sleep(2)

logout= WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']"))
)
logout.click()
time.sleep(1)

WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.NAME, "username"))
)
time.sleep(1)

driver.quit()
