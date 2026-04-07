from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HomePage(BasePage):
    TITLE = (By.ID, "home-title")
    SUBTITLE = (By.ID, "home-subtitle")
    LOGIN_LINK = (By.ID, "login-link")
    PROFILE_LINK = (By.ID, "profile-link")

    def open_home(self):
        self.open("/")

    def click_login(self):
        self.wait_visible(*self.LOGIN_LINK).click()

    def click_profile(self):
        self.wait_visible(*self.PROFILE_LINK).click()
