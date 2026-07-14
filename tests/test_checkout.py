import pytest
import json
from pages.login_page import LoginPage
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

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
    
    home_page = HomePage(browser)
    home_page.add_to_cart_by_index(0)
    home_page.click_cart()
    
    cart_page = CartPage(browser)
    cart_page.click_checkout()
    
    yield CheckoutPage(browser), test_data

@pytest.mark.smoke
@pytest.mark.ui
def test_checkout_flow(setup):
    checkout_page, test_data = setup
    
    info = test_data["checkout"]["valid_info"]
    checkout_page.fill_checkout_info(
        info["first_name"],
        info["last_name"],
        info["postal_code"]
    )
    
    checkout_page.click_continue()
    checkout_page.click_finish()
    
    assert checkout_page.get_thank_you_message() == "Thank you for your order!"

@pytest.mark.regression
@pytest.mark.ui
@pytest.mark.parametrize("first_name, last_name, postal_code", [
    ("", "Doe", "12345"),
    ("John", "", "12345"),
    ("John", "Doe", "")
])
def test_checkout_missing_required_fields(setup, first_name, last_name, postal_code):
    checkout_page, _ = setup
    checkout_page.fill_checkout_info(first_name, last_name, postal_code)
    checkout_page.click_continue()
    
    assert "Error" in checkout_page.get_error_message()