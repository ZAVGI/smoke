from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    TITLE = (By.ID, "login-title")
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    SUBMIT = (By.ID, "submit-login")
    ERROR = (By.ID, "login-error")

    def open_login(self):
        self.open("/login")

    def login(self, username: str, password: str):
        self.wait_visible(*self.USERNAME).clear()
        self.wait_visible(*self.USERNAME).send_keys(username)
        self.wait_visible(*self.PASSWORD).clear()
        self.wait_visible(*self.PASSWORD).send_keys(password)
        self.wait_visible(*self.SUBMIT).click()
