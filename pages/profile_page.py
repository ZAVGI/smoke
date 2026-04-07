from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class ProfilePage(BasePage):
    TITLE = (By.ID, "profile-title")
    NAME = (By.ID, "profile-name")
    LOGOUT_LINK = (By.ID, "logout-link")

    def open_profile(self):
        self.open("/profile")

    def click_logout(self):
        self.wait_visible(*self.LOGOUT_LINK).click()
