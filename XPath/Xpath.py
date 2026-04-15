from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/login")

time.sleep(2)

username = driver.find_element(By.XPATH, "//input[@id='username']")
username.send_keys("tomsmith")

password = driver.find_element(By.XPATH, "//input[@id='password']")
password.send_keys("SuperSecretPassword!")

login_button = driver.find_element(By.XPATH, "//button[@type='submit']")
login_button.click()

time.sleep(5)

driver.quit()