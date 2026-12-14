from selenium.webdriver.common.by import By
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from conftest import browser


def test_exception_page(browser):
    browser.get("https://the-internet.herokuapp.com/")

    try:
        element = browser.find_element(By.XPATH, "//input[@id='example-filters']")

    except NoSuchElementException:
        print("Element not found")

