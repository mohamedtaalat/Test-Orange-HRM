from selenium.webdriver.common.by import By

from base.base_file import Base
from pages.login_page import LoginPage


class Dashboard(Base):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    def click_assign_leave(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@title='Assign Leave']//*[name()='svg']//*[name()='g' and contains(@fill,'currentCol')]//*[name()='path' and contains(@class,'cls-1')]"
        ).click()

    def click_leave_list(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@title='Leave List']//*[name()='svg']"
        ).click()

    def click_time_sheet(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@title='Timesheets']//*[name()='svg']"
        ).click()

    def click_apply_leave(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@title='Apply Leave']//*[name()='svg']"
        ).click()

    def click_my_leave(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@title='My Leave']//*[name()='svg']//*[name()='g' and contains(@fill,'currentCol')]//*[name()='path' and contains(@class,'cls-1')]"
        ).click()

    def click_my_time_sheet(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//button[@title='My Timesheet']//*[name()='svg']"
        ).click()

