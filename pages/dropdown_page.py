from selenium.webdriver.support.ui import Select    # we are working on the dropdown, so this class will provide method to interact with
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from locators.dropdown_locators import DropdownLocators


class DropdownPage:
    def __init__(self,driver):
        self.driver  = driver


    def wait_for_element(self, locator):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located(locator))
        return element
    #
    # def select_option(self, locator, value):
    #     dropdown_element = self.wait_for_element(locator)
    #     dropdown = Select(dropdown_element)
    #     #dropdown.select_by_visible_text(value) - using display text (method 1 for dropdown check)
    #     #dropdown.select_by_value(value)  - using value (method 2 for dropdown check )
    #     dropdown.select_by_index(value)    # - using index (method 3 for dropdown check)
    #
    # def get_selected_option(self, locator):
    #     dropdown_element = self.wait_for_element(locator)
    #     dropdown = Select(dropdown_element)
    #     selected_option = dropdown.first_selected_option
    #     return selected_option.text

    def open_custom_dropdown(self):
        dropdown = self.wait_for_element(DropdownLocators.CUSTOM_DROPDOWN)
        dropdown.click()

    def select_custom_option(self):
        option = self.wait_for_element(DropdownLocators.OPTION)
        option.click()




