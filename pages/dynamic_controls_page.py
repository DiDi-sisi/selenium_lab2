from selenium.webdriver.common.by import By
from .base_page import BasePage

class DynamicControlsPage(BasePage):
    CHECKBOX = (By.ID, "checkbox")
    REMOVE_ADD_BUTTON = (By.CSS_SELECTOR, "#checkbox-example button")
    ENABLE_DISABLE_BUTTON = (By.CSS_SELECTOR, "#input-example button")
    TEXT_INPUT = (By.CSS_SELECTOR, "#input-example input")
    MESSAGE = (By.ID, "message")

    def click_remove_add(self):
        self.click(self.REMOVE_ADD_BUTTON)

    def click_enable_disable(self):
        self.click(self.ENABLE_DISABLE_BUTTON)

    def get_message_text(self):
        return self.get_text(self.MESSAGE)

    def is_checkbox_present(self):
        return len(self.driver.find_elements(*self.CHECKBOX)) > 0

    def is_input_enabled(self):
        return self.find_element(self.TEXT_INPUT).is_enabled()

    def type_in_input(self, text):
        self.send_keys(self.TEXT_INPUT, text)