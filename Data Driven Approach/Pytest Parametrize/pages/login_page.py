from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    def __init__(self, driver):
        self.driver = driver

    username = (By.NAME, "username")
    password = (By.NAME, "password")
    login_btn = (By.XPATH, "//button[@type='submit']")
    error = (By.CSS_SELECTOR, ".oxd-alert-content-text")

    def login(self, user, pwd):
        WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.username)
        ).send_keys(user)

        self.driver.find_element(*self.password).send_keys(pwd)

        WebDriverWait(self.driver, 10).until(
            EC.element_to_be_clickable(self.login_btn)
        ).click()

    def get_error(self):
        return WebDriverWait(self.driver, 10).until(
            EC.visibility_of_element_located(self.error)
        ).text