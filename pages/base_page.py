"""Parent class for every page object. Holds what all pages share."""
from utils.config import BASE_URL


class BasePage:
    def __init__(self, page):
        self.page = page

    def open(self, path=""):
        self.page.goto(f"{BASE_URL}{path}")

    def title(self):
        return self.page.title()
