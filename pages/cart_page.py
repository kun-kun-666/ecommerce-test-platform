from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CartPage(BasePage):
    URL = "/cart.html"
    
    REMOVE_BUTTONS = (By.CSS_SELECTOR, "[data-test^='remove']")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CART_ITEM_NAMES = (By.CSS_SELECTOR, "[data-test='inventory-item-name']")
    CART_ITEM_PRICES = (By.CSS_SELECTOR, "[data-test='inventory-item-price']")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def load(self):
        self.navigate_to(self.URL)
    
    def get_cart_items(self):
        items = []
        names = self.driver.find_elements(*self.CART_ITEM_NAMES)
        prices = self.driver.find_elements(*self.CART_ITEM_PRICES)
        
        for name, price in zip(names, prices):
            items.append({
                "name": name.text,
                "price": float(price.text.replace("$", ""))
            })
        
        return items
    
    def remove_item_by_index(self, index):
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        if index < len(buttons):
            buttons[index].click()
            self.logger.info(f"Removed item at index {index} from cart")
        else:
            raise IndexError(f"Item index {index} out of range")
    
    def remove_item_by_name(self, item_name):
        items = self.driver.find_elements(*self.CART_ITEM_NAMES)
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        
        for i, item in enumerate(items):
            if item.text == item_name:
                buttons[i].click()
                self.logger.info(f"Removed item '{item_name}' from cart")
                return
        
        raise ValueError(f"Item '{item_name}' not found in cart")
    
    def click_checkout(self):
        self.click(self.CHECKOUT_BUTTON)
    
    def click_continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING_BUTTON)
    
    def clear_cart(self):
        buttons = self.driver.find_elements(*self.REMOVE_BUTTONS)
        for button in buttons:
            button.click()
        self.logger.info("Cleared all items from cart")