import pytest
from playwright.sync_api import expect

from pages.products_page import ProductsPage


@pytest.mark.ui
@pytest.mark.smoke
def test_products_page_lists_products(page):
    products = ProductsPage(page)
    products.open()
    assert products.product_count() > 0


@pytest.mark.ui
@pytest.mark.parametrize("word", ["top", "tshirt", "jean"])
def test_search_product(page, word):
    products = ProductsPage(page)
    products.open()
    products.search(word)
    expect(products.searched_title).to_be_visible()
    assert products.product_count() > 0


@pytest.mark.ui
def test_add_product_to_cart(page):
    products = ProductsPage(page)
    products.open()
    products.add_product_to_cart(0)
    cart = products.view_cart_after_add()
    assert cart.item_count() == 1
