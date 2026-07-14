from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class CheckoutPage(BasePage):
    URL = "/checkout-step-one.html"
    
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")
    FINISH_BUTTON = (By.ID, "finish")
    SUMMARY_TOTAL = (By.CSS_SELECTOR, "[data-test='total']")
    THANK_YOU_MESSAGE = (By.CSS_SELECTOR, ".complete-header")
    
    def __init__(self, driver):
        super().__init__(driver)
    
    def load(self):
        self.navigate_to(self.URL)
    
    def enter_first_name(self, first_name):
        self.send_keys(self.FIRST_NAME_INPUT, first_name)
    
    def enter_last_name(self, last_name):
        self.send_keys(self.LAST_NAME_INPUT, last_name)
    
    def enter_postal_code(self, postal_code):
        self.send_keys(self.POSTAL_CODE_INPUT, postal_code)
    
    def fill_checkout_info(self, first_name, last_name, postal_code):
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)
    
    def click_continue(self):
        self.click(self.CONTINUE_BUTTON)
    
    def click_cancel(self):
        self.click(self.CANCEL_BUTTON)
    
    def click_finish(self):
        self.click(self.FINISH_BUTTON)
    
    def get_error_message(self):
        return self.get_text(self.ERROR_MESSAGE)
    
    def get_total_price(self):
        total_text = self.get_text(self.SUMMARY_TOTAL)
        return float(total_text.replace("Total: $", ""))
    
    def get_thank_you_message(self):
        return self.get_text(self.THANK_YOU_MESSAGE)