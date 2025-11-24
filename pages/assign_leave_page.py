from selenium.webdriver.common.by import By

from base.base_file import Base


class AssignLeavePage(Base):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    def write_employee_name(self,name):
        self.wait_until_element_be_visible(
            By.XPATH,
            "//input[@placeholder='Type for hints...']"
        ).send_keys(name)

    def click_drop_menu(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//i[@class='oxd-icon bi-caret-up-fill oxd-select-text--arrow']"
        ).click()


