from pages.window_page import WindowPage
from selenium.webdriver.common.by import By

def test_window_page(browser):
    browser.get("https://the-internet.herokuapp.com/windows?utm_source=chatgpt.com")

    window_page = WindowPage(browser)
    parent = window_page.get_parent_window()
    window_page.click_here_window()
    all_windows = window_page.get_all_window()
    window_page.switch_to_child_window(parent)

    window_page.close_current_window()
    window_page.switch_to_parent_window(parent)

    # heading = browser.find_element(By.TAG_NAME, "h3").text
    # assert heading == "New Window"

    parent_heading = browser.find_element(By.TAG_NAME, "h3").text
    assert parent_heading == "Opening a new window"
