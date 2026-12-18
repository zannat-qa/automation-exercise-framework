from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Locators
        self.cart_rows = page.locator("#cart_info_table tbody tr")
        self.empty_cart_message = page.locator("#empty_cart")
        self.checkout_button = page.locator("text=Proceed To Checkout")

    # Actions
    def open(self):
        super().open("/view_cart")

    def item_count(self):
        return self.cart_rows.count()

    def remove_item(self, index=0):
        self.cart_rows.nth(index).locator("a.cart_quantity_delete").click()
