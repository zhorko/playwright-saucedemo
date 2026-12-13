import pytest
from playwright.sync_api import expect, Page
from pages.login_page import LoginPage

@pytest.fixture
def logged_in_page(page: Page):
    login_page = LoginPage(page)
    
    username = "standard_user"
    password = "secret_sauce"
    
    login_page.open_login()
    login_page.login(username, password)
    
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html") 

    return page