import pytest

from playwright.sync_api import expect, Page
from pages.login_page import LoginPage


def test_login(page: Page):
    login_page = LoginPage(page)

    username = "standard_user"
    password = "secret_sauce"
    
    login_page.open_login()
    login_page.login(username, password)
    
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")    

@pytest.mark.parametrize(
        "username, password, expected_error",
        [
            ("standard_user", "wrong_password", "Username and password do not match any user in this service"),
            ("locked_out_user", "secret_sauce", "Sorry, this user has been locked out."),
            ("", "secret_sauce", "Username is required"),
        ],
        ids=["wrong password", "locked out user", "missing username"]
)
def test_failed_login(page: Page, username, password, expected_error):
    login_page = LoginPage(page)
    
    login_page.open_login()
    login_page.login(username, password)
    
    expect(login_page.error_message).to_contain_text(expected_error)