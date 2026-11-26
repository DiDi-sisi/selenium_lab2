from selenium.webdriver.common.by import By
from .base_page import BasePage

class DynamicLoadingPage(BasePage):
    START_BUTTON = (By.CSS_SELECTOR, "#start button")
    FINISH_TEXT = (By.CSS_SELECTOR, "#finish h4")
    LOADING_INDICATOR = (By.ID, "loading")

    def start_loading(self):
        self.click(self.START_BUTTON)

    def get_finish_text(self):
        return self.get_text(self.FINISH_TEXT)