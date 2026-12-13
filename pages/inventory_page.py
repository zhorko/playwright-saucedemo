from playwright.sync_api import Page

class InventoryPage:

    def __init__(self, page: Page):
        self.page = page
        self.cart_badge = self.page.locator("[data-test='shopping-cart-badge']")
        self.cart_link = self.page.locator("[data-test='shopping-cart-link']")

    def open_cart(self):
        self.cart_link.click()

    def add_to_cart(self, product):
        self.page.locator(f"[data-test='add-to-cart-{product}']").click()

    def remove_btn(self, product):
        return self.page.locator(f"[data-test='remove-{product}']")