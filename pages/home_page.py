from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    URL = "/"
    
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "[data-test^='add-to-cart'], [data-test^='remove-from-cart']")
    CART_ICON = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")
    PRODUCT_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    PRODUCT_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    MENU_BUTTON = (By.ID, "react-burger-menu-btn")
    LOGOUT_BUTTON = (By.ID, "logout_sidebar_link")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def load(self):
        self.driver.get("https://www.saucedemo.com")
    
    def add_to_cart_by_index(self, index):
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        if index < len(buttons):
            buttons[index].click()
            self.logger.info(f"Added product at index {index} to cart")
        else:
            raise IndexError(f"Product index {index} out of range")
    
    def add_product_to_cart(self, product_name):
        products = self.driver.find_elements(*self.PRODUCT_NAMES)
        buttons = self.driver.find_elements(*self.ADD_TO_CART_BUTTONS)
        
        for i, product in enumerate(products):
            if product.text == product_name:
                buttons[i].click()
                self.logger.info(f"Added product '{product_name}' to cart")
                return
        
        raise ValueError(f"Product '{product_name}' not found")
    
    def click_cart(self):
        self.click(self.CART_ICON)
    
    def get_cart_count(self):
        if self.is_element_present(self.CART_BADGE):
            return int(self.get_text(self.CART_BADGE))
        return 0
    
    def get_product_prices(self):
        prices = self.driver.find_elements(*self.PRODUCT_PRICES)
        return [float(price.text.replace("$", "")) for price in prices]
    
    def get_product_names(self):
        names = self.driver.find_elements(*self.PRODUCT_NAMES)
        return [name.text for name in names]
    
    def logout(self):
        self.click(self.MENU_BUTTON)
        self.click(self.LOGOUT_BUTTON)