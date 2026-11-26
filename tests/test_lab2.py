import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.dynamic_loading_page import DynamicLoadingPage
from pages.dynamic_controls_page import DynamicControlsPage

BASE_URL = "https://the-internet.herokuapp.com"

def test_dynamic_loading_1(browser, wait):
    page = DynamicLoadingPage(browser)
    page.open(f"{BASE_URL}/dynamic_loading/1")
    page.start_loading()
    
    # Ждем, пока элемент с текстом станет видимым на странице
    wait.until(EC.visibility_of_element_located(page.FINISH_TEXT))
    
    assert page.get_finish_text() == "Hello World!"

def test_dynamic_loading_2(browser, wait):
    page = DynamicLoadingPage(browser)
    page.open(f"{BASE_URL}/dynamic_loading/2")
    page.start_loading()
    
    # Ждем, пока элемент вообще появится в DOM-дереве
    wait.until(EC.presence_of_element_located(page.FINISH_TEXT))
    
    assert page.get_finish_text() == "Hello World!"

def test_dynamic_controls_checkbox(browser, wait):
    page = DynamicControlsPage(browser)
    page.open(f"{BASE_URL}/dynamic_controls")
    
    # Ждем, пока кнопка станет кликабельной
    wait.until(EC.element_to_be_clickable(page.REMOVE_ADD_BUTTON)).click()
    
    # Ждем, пока исчезнет чекбокс
    wait.until(EC.invisibility_of_element_located(page.CHECKBOX))
    
    assert page.is_checkbox_present() is False

def test_dynamic_controls_input(browser, wait):
    page = DynamicControlsPage(browser)
    page.open(f"{BASE_URL}/dynamic_controls")
    
    # Ждем, пока поле ввода станет активным (кнопка кликабельна)
    wait.until(EC.element_to_be_clickable(page.ENABLE_DISABLE_BUTTON)).click()
    
    # Ждем появления текста "It's enabled!"
    wait.until(EC.text_to_be_present_in_element(page.MESSAGE, "It's enabled!"))
    
    assert page.is_input_enabled() is True
    page.type_in_input("Selenium")

def test_dynamic_controls_disable(browser, wait):
    page = DynamicControlsPage(browser)
    page.open(f"{BASE_URL}/dynamic_controls")
    
    wait.until(EC.element_to_be_clickable(page.ENABLE_DISABLE_BUTTON)).click()
    wait.until(EC.text_to_be_present_in_element(page.MESSAGE, "It's enabled!"))
    
    # Отключаем поле обратно
    wait.until(EC.element_to_be_clickable(page.ENABLE_DISABLE_BUTTON)).click()
    
    # Ждем, пока поле перестанет быть активным
    wait.until(EC.text_to_be_present_in_element(page.MESSAGE, "It's disabled!"))
    
    assert page.is_input_enabled() is False