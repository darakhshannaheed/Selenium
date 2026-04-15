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
password.send_keys("admin123")


login_btn = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']")))
login_btn.click()

WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']")))
time.sleep(5)
driver.quit()
