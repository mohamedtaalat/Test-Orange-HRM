from selenium.webdriver.common.by import By

from base.base_file import Base


class LeaveListPage(Base):
    def __init__(self,driver):
        super().__init__(driver)
        self.driver = driver

    def click_to_select_from_date(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//div[@class='oxd-grid-4 orangehrm-full-width-grid']//div[1]//div[1]//div[2]//div[1]//div[1]//i[1]"
        ).click()

    def select_from_date(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//div[@class='oxd-date-input-link --today']"
        ).click()

    def click_to_select_to_date(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//body/div[@id='app']/div[@class='oxd-layout orangehrm-upgrade-layout']/div[@class='oxd-layout-container']/div[@class='oxd-layout-context']/div[@class='orangehrm-background-container']/div[@class='oxd-table-filter']/div[@class='oxd-table-filter-area']/form[@class='oxd-form']/div[@class='oxd-form-row']/div[@class='oxd-grid-4 orangehrm-full-width-grid']/div[2]/div[1]/div[2]/div[1]/div[1]/i[1]"
        ).click()

    def select_to_date(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//div[@class='oxd-date-input-link --today']"
        ).click()

    def click_drop_down(self):
        self.wait_until_be_clickable(
            By.XPATH,
            "//i[@class='oxd-icon bi-caret-up-fill oxd-select-text--arrow']"
        ).click()

