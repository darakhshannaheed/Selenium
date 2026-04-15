from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
driver = webdriver.Chrome()

#step 1: Google open
driver.get("https://google.com")
#step 2: find search box
search_box = WebDriverWait(driver, 20).until(EC.presence_of_element_located((By.NAME, "q")))
search_box.send_keys("Python Tutorial geeks for geeks")
search_box.send_keys(Keys.ENTER)



WebDriverWait(driver, 10).until(EC.title_contains("Python"))

driver.quit()