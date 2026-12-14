from pages.rigth_click_page import RightClickPage

def test_right_click_page(browser):
    browser.get("https://testautomationpractice.blogspot.com/?utm_source=chatgpt.com")

    right_click_page = RightClickPage(browser)
    right_click_page.right_click_button()
    simplebutton_click = right_click_page.get_the_simple_alert_text()
    print("Button name:::" + simplebutton_click)
    assert simplebutton_click == "Simple Alert"

