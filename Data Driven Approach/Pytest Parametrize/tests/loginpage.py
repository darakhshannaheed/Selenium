import pytest
from pages.login_page import LoginPage
from utils.config import BASE_URL

@pytest.mark.parametrize("username, password, expected", [
    ("Admin", "admin123", "dashboard"),
    ("wrong", "wrong123", "Invalid"),
    ("admin", "wrong", "Invalid"),
])

def test_login_data(driver, username, password, expected):
    driver.get(BASE_URL)
    login = LoginPage(driver)
    login.login(username, password)

    if expected == "dashboard":
        assert "dashboard" in driver.current_url.lower()
    else:
        assert "Invalid" in login.get_error()
