from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.wikipedia.org")

time.sleep(3)

search_box = driver.find_element(By.ID, "searchInput")
search_box.send_keys("Python programming")

time.sleep(5)

driver.quit()