from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.profile_page import ProfilePage


def test_home_page_content_and_visibility(driver, base_url):
    home = HomePage(driver, base_url)
    home.open_home()

    assert home.wait_visible(*home.TITLE).is_displayed()
    assert home.wait_visible(*home.SUBTITLE).text == "Simple app for Selenium POM tests"
    assert home.wait_visible(*home.LOGIN_LINK).is_displayed()
    assert driver.current_url.endswith("/")


def test_invalid_login_shows_error(driver, base_url):
    login = LoginPage(driver, base_url)
    login.open_login()
    login.login("demo", "wrong")

    assert login.wait_visible(*login.ERROR).text == "Invalid credentials"
    assert driver.current_url.endswith("/login")


def test_success_login_redirects_to_profile(driver, base_url):
    login = LoginPage(driver, base_url)
    profile = ProfilePage(driver, base_url)

    login.open_login()
    login.login("demo", "pass123")

    assert profile.wait_visible(*profile.TITLE).is_displayed()
    assert profile.wait_visible(*profile.NAME).text == "Hello, demo!"
    assert "/profile" in driver.current_url


def test_profile_to_logout_to_home_flow(driver, base_url):
    login = LoginPage(driver, base_url)
    profile = ProfilePage(driver, base_url)
    home = HomePage(driver, base_url)

    login.open_login()
    login.login("demo", "pass123")
    profile.click_logout()

    assert home.wait_visible(*home.TITLE).text == "Welcome to Demo App"
    assert home.wait_visible(*home.LOGIN_LINK).is_displayed()
    assert driver.current_url.endswith("/")
