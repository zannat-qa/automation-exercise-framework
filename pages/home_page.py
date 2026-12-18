from pages.base_page import BasePage


class HomePage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        # Locators
        self.logo = page.locator("img[alt='Website for automation practice']")
        self.signup_login_link = page.locator("a[href='/login']")
        self.products_link = page.locator("a[href='/products']")
        self.cart_link = page.locator("header a[href='/view_cart']")
        self.logged_in_as = page.locator("text=Logged in as")
        self.logout_link = page.locator("a[href='/logout']")

    # Actions
    def open(self):
        super().open("/")

    def go_to_login(self):
        self.signup_login_link.click()
        from pages.login_page import LoginPage
        return LoginPage(self.page)

    def go_to_products(self):
        self.products_link.click()
        from pages.products_page import ProductsPage
        return ProductsPage(self.page)

    def go_to_cart(self):
        self.cart_link.click()
        from pages.cart_page import CartPage
        return CartPage(self.page)

    def logout(self):
        self.logout_link.click()
