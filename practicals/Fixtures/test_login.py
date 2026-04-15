from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

def test_login(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/")

    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))

    )
    password= driver.find_element(By.NAME, "password")

    username.send_keys("Admin")
    password.send_keys("admin123")

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    dashboard = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
    )

    assert dashboard.is_displayed()

def test_invalid(driver):
    driver.get("https://opensource-demo.orangehrmlive.com/")

    username = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )

    password = driver.find_element(By.NAME, "password")

    username.send_keys("wrong")
    password.send_keys("wrong")

    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    error = WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, ".oxd-alert-content-text"))
    )

    assert "Invalid" in error.text