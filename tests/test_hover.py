from pages.hover_page import HoverPage


def test_hover_page(browser):
    browser.get("https://the-internet.herokuapp.com/hovers")

    hover_page = HoverPage(browser)
    hover_page.hover_over_first_user()
    first_name = hover_page.get_hover_text()
    print(first_name)
    assert first_name == "name: user1"

