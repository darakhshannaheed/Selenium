from pages.login_page import LoginPage
from utils.config import BASE_URL

def test_valid_login(driver):
    driver.get(BASE_URL)
    login = LoginPage(driver)

    login.login("Admin", "admin123")

    assert "dashboard" in driver.current_url.lower()


def test_invalid_login(driver):
    driver.get(BASE_URL)
    login = LoginPage(driver)

    login.login("wrong", "wrong")

    assert "Invalid" in login.get_error()