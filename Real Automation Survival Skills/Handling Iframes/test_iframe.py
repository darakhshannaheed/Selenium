from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_iframe")

# Step 1: outer iframe में जाओ
WebDriverWait(driver, 10).until(
    EC.frame_to_be_available_and_switch_to_it((By.ID, "iframeResult"))
)

# Step 2: inner iframe में जाओ (index से)
WebDriverWait(driver, 10).until(
    EC.frame_to_be_available_and_switch_to_it((By.TAG_NAME, "iframe"))
)

# Step 3: body पकड़ो
body = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.TAG_NAME, "body"))
)

# Step 4: text लिखो
body.send_keys(Keys.CONTROL + "a")
body.send_keys("Hello Darakhshan")

input("देख लो output... Enter दबाओ")
driver.quit()
