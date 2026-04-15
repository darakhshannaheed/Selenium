from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

def test_login():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/")

    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )

    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
    password = WebDriverWait(driver, 10).until (
        EC.visibility_of_element_located((By.NAME, "password"))
    )
    username.send_keys("Admin")
    password.send_keys("admin123")
    login_btn= WebDriverWait(driver,10).until(
    EC.visibility_of_element_located((By.XPATH, "//button[@type='submit']")))
    login_btn.click()

    dashboard= WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
    )

    assert dashboard.is_displayed()

    driver.quit()

def test_invalid():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/")
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))

    )
    password = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )
    username.send_keys("wronghehe")
    password.send_keys("6twronggg")
    login_btn= WebDriverWait(driver,10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
    )
    login_btn.click()
    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//p[contains(@class, 'alert')]"))
    )
    print(driver.page_source)
    assert "Invalid" in error.text

    driver.quit()


def test_logout():
    driver = webdriver.Chrome()
    driver.get("https://opensource-demo.orangehrmlive.com/")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "body"))
    )
    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
    password = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "password"))
    )
    username.send_keys("Admin")
    password.send_keys("admin123")
    login_btn= WebDriverWait(driver,10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
    )
    login_btn.click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
    )
    profile= WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//span[@class= 'oxd-userdropdown-tab']"))
    )
    profile.click()
    logout= WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']"))
    )
    logout.click()
    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, 'username'))
    )