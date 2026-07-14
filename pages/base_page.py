from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from utils.logger import Logger

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.logger = Logger(__name__)
        self.wait = WebDriverWait(driver, 10)
    
    def wait_for_element(self, locator):
        try:
            element = self.wait.until(EC.presence_of_element_located(locator))
            return element
        except TimeoutException:
            self.logger.error(f"Element not found: {locator}")
            raise
    
    def wait_for_element_clickable(self, locator):
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            return element
        except TimeoutException:
            self.logger.error(f"Element not clickable: {locator}")
            raise
    
    def click(self, locator):
        element = self.wait_for_element_clickable(locator)
        element.click()
        self.logger.info(f"Clicked on element: {locator}")
    
    def send_keys(self, locator, text):
        element = self.wait_for_element(locator)
        element.clear()
        element.send_keys(text)
        self.logger.info(f"Entered text '{text}' into element: {locator}")
    
    def get_text(self, locator):
        element = self.wait_for_element(locator)
        return element.text
    
    def get_attribute(self, locator, attribute):
        element = self.wait_for_element(locator)
        return element.get_attribute(attribute)
    
    def is_element_present(self, locator):
        try:
            self.wait_for_element(locator)
            return True
        except TimeoutException:
            return False
    
    def navigate_to(self, url):
        self.driver.get(url)
        self.logger.info(f"Navigated to: {url}")
    
    def get_current_url(self):
        return self.driver.current_url
    
    def get_title(self):
        return self.driver.title