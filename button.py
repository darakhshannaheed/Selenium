from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

username = driver.find_element(By.ID, "username")
username.send_keys("tomsmith")

password = driver.find_element(By.ID, "password")
password.send_keys("SuperSecretPassword!")

login_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
login_btn.click()

time.sleep(5)

driver.quit()