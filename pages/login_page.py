from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)  # calling the BasePage constructor
        # Locators: login form
        self.input_email = page.locator("[data-qa='login-email']")
        self.input_password = page.locator("[data-qa='login-password']")
        self.login_button = page.locator("[data-qa='login-button']")
        self.error_message = page.locator("text=Your email or password is incorrect!")
        # Locators: signup form
        self.signup_name = page.locator("[data-qa='signup-name']")
        self.signup_email = page.locator("[data-qa='signup-email']")
        self.signup_button = page.locator("[data-qa='signup-button']")
        # Locators: after login
        self.logged_in_as = page.locator("text=Logged in as")
        self.logout_link = page.locator("a[href='/logout']")

    # Actions
    def open(self):
        super().open("/login")

    def login(self, email, password):
        self.input_email.fill(email)
        self.input_password.fill(password)
        self.login_button.click()

    def start_signup(self, name, email):
        self.signup_name.fill(name)
        self.signup_email.fill(email)
        self.signup_button.click()

    def logout(self):
        self.logout_link.click()
