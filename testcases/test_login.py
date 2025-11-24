import time
import pytest
from conftest import driver
from pages.login_page import LoginPage


@pytest.mark.usefixtures("driver")
class TestLogin:
    def test_login(self,driver):
        lg = LoginPage(driver)
        lg.login("Admin","admin123")
        time.sleep(2)