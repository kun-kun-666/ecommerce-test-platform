import pytest
import json
from pages.login_page import LoginPage
from pages.home_page import HomePage

@pytest.fixture
def login_page(browser, base_url):
    browser.get(base_url)
    return LoginPage(browser)

@pytest.fixture
def test_data():
    with open("data/test_data.json", "r", encoding="utf-8") as f:
        return json.load(f)

@pytest.mark.smoke
@pytest.mark.ui
def test_successful_login(login_page, test_data, browser):
    login_page.login(
        test_data["login"]["valid_credentials"]["username"],
        test_data["login"]["valid_credentials"]["password"]
    )
    
    home_page = HomePage(browser)
    assert home_page.get_title() == "Swag Labs"
    assert home_page.get_current_url() == "https://www.saucedemo.com/inventory.html"

@pytest.mark.regression
@pytest.mark.ui
@pytest.mark.parametrize("credentials", [
    ("invalid_user", "secret_sauce"),
    ("standard_user", "wrong_password"),
    ("", "secret_sauce"),
    ("standard_user", "")
])
def test_invalid_login(login_page, credentials):
    username, password = credentials
    login_page.login(username, password)
    
    assert "Epic sadface" in login_page.get_error_message()

@pytest.mark.regression
@pytest.mark.ui
def test_locked_out_user_login(login_page, test_data):
    login_page.login(
        test_data["login"]["locked_out_user"]["username"],
        test_data["login"]["locked_out_user"]["password"]
    )
    
    assert "locked out" in login_page.get_error_message().lower()