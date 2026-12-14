from pages.double_click_page import DoubleClickPage

def test_double_click_page(browser):
    browser.get("https://testautomationpractice.blogspot.com/?utm_source=chatgpt.com")

    double_click_page = DoubleClickPage(browser)
    double_click_page.double_click_button()
    button_name = double_click_page.get_copy_button_text()
    print(button_name)
    assert  button_name == "Copy Text"