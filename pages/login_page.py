from playwright.sync_api import Page

class LoginPage:

    def __init__(self, page: Page):
        self.page = page
        self.user_loc = self.page.locator("[data-test='username']")
        self.pass_loc = self.page.locator("[data-test='password']")
        self.login_loc = self.page.locator("[data-test='login-button']")
        self.error_message = self.page.locator("[data-test='error']")

    def open_login(self):
        self.page.goto("https://www.saucedemo.com")

    def login(self, username, password):
        self.user_loc.fill(username)
        self.pass_loc.fill(password)
        self.login_loc.click()