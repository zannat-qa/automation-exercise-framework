from pages.base_page import BasePage


class ProductsPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Locators
        self.search_input = page.locator("#search_product")
        self.search_button = page.locator("#submit_search")
        self.searched_title = page.locator("text=Searched Products")
        self.product_cards = page.locator(".features_items .productinfo")
        self.continue_shopping = page.locator("button.close-modal")
        self.view_cart_in_popup = page.locator("#cartModal a[href='/view_cart']")

    # Actions
    def open(self):
        super().open("/products")

    def search(self, word):
        self.search_input.fill(word)
        self.search_button.click()

    def product_count(self):
        return self.product_cards.count()

    def add_product_to_cart(self, index=0):
        """Add the product at position `index` (0 = first) to the cart."""
        self.product_cards.nth(index).locator("a.add-to-cart").click()

    def continue_shopping_after_add(self):
        self.continue_shopping.click()

    def view_cart_after_add(self):
        self.view_cart_in_popup.click()
        from pages.cart_page import CartPage
        return CartPage(self.page)
