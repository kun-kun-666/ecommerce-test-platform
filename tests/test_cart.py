import pytest
import json
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage

@pytest.fixture
def setup(browser, base_url):
    browser.get(base_url)
    login_page = LoginPage(browser)
    with open("data/test_data.json", "r", encoding="utf-8") as f:
        test_data = json.load(f)
    
    login_page.login(
        test_data["login"]["valid_credentials"]["username"],
        test_data["login"]["valid_credentials"]["password"]
    )
    
    yield HomePage(browser), CartPage(browser), test_data

@pytest.mark.smoke
@pytest.mark.ui
def test_add_to_cart(setup):
    home_page, cart_page, test_data = setup
    
    product_name = test_data["products"]["product_names"][0]
    home_page.add_product_to_cart(product_name)
    
    assert home_page.get_cart_count() == 1
    
    home_page.click_cart()
    items = cart_page.get_cart_items()
    
    assert len(items) == 1
    assert items[0]["name"] == product_name

@pytest.mark.regression
@pytest.mark.ui
def test_add_multiple_products_to_cart(setup):
    home_page, cart_page, test_data = setup
    
    current_count = home_page.get_cart_count()
    
    home_page.add_to_cart_by_index(0)
    home_page.add_to_cart_by_index(1)
    home_page.add_to_cart_by_index(2)
    
    assert home_page.get_cart_count() == current_count + 3

@pytest.mark.regression
@pytest.mark.ui
def test_remove_item_from_cart(setup):
    home_page, cart_page, test_data = setup
    
    home_page.add_to_cart_by_index(0)
    
    assert home_page.get_cart_count() >= 1
    
    home_page.click_cart()
    items_before = len(cart_page.get_cart_items())
    cart_page.remove_item_by_index(0)
    items_after = len(cart_page.get_cart_items())
    
    assert items_after == items_before - 1