from playwright.sync_api import expect, Page
from pages.inventory_page import InventoryPage


def test_add_to_cart(logged_in_page: Page):
    inv_page = InventoryPage(logged_in_page)

    prod_name = "sauce-labs-backpack"
    inv_page.add_to_cart(prod_name)

    expect(inv_page.remove_btn(prod_name)).to_be_visible()
    expect(inv_page.cart_badge).to_have_text("1")

    inv_page.open_cart()
    expect(logged_in_page).to_have_url("https://www.saucedemo.com/cart.html")