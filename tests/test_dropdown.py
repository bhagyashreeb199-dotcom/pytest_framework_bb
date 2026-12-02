from conftest import browser
from pages.dropdown_page import DropdownPage
from locators.dropdown_locators import DropdownLocators

# def test_select_dropdown_option(browser):
#     browser.get("https://the-internet.herokuapp.com/dropdown")    # open thr dropdown page
#     dropdown_page = DropdownPage(browser)
#     # dropdown_page.select_option(DropdownLocators.DROPDOWN, "Option 2")   - using display text (method 1 for dropdown check)
#     #dropdown_page.select_option(DropdownLocators.DROPDOWN, "1")   - using index (method 2 for dropdown check)
#     # dropdown_page.select_option(DropdownLocators.DROPDOWN, 2)   # using index (method for dropdown check)
#     # selected_value = dropdown_page.get_selected_option(DropdownLocators.DROPDOWN)
#     # assert selected_value == "Option 2"

def test_select_custom_dropdown_option(browser):
    browser.get("https://demoqa.com/select-menu")

    dropdown_page = DropdownPage(browser)
    dropdown_page.open_custom_dropdown()
    dropdown_page.select_custom_option()
    selected_value = dropdown_page.wait_for_element(DropdownLocators.CUSTOM_DROPDOWN).text
    assert selected_value == "Group 2, option 1"





