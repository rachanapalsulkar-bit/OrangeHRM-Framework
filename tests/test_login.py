from playwright.sync_api import expect

from pages.login_page import LoginPage


def test_valid_login(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("Admin", "admin123")
    # wait for the dashboard url pattern; increase timeout if needed
    page.wait_for_url("**/dashboard/**", timeout=15000)
    login_page.assert_login_success()


def test_invalid_login(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("wronguser", "wrongpass")
    login_page.assert_login_failed("Invalid credentials")
