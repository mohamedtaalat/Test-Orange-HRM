import time

from selenium.webdriver.common.by import By

from base.base_file import Base


class LoginPage(Base):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    def write_username(self,username):
        self.wait_until_element_be_visible(
            By.XPATH,
            "//input[@placeholder='Username']"
        ).send_keys(username)


    def write_password(self,password):
        (self.wait_until_element_be_visible(
            By.XPATH,
            "//input[@placeholder='Password']"
        )
         .send_keys(password))

    def click_login(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@type='submit']"
        ).click()

    def login(self,username,password):
        self.write_username(username)
        self.write_password(password)
        self.click_login()

    def click_forget_password(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//p[@class='oxd-text oxd-text--p orangehrm-login-forgot-header']"
        ).click()