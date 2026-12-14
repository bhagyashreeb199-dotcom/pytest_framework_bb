
def test_screenshot_page(browser):
    browser.get("https://the-internet.herokuapp.com/")
    browser.save_screenshot("homepage.png")
    print("Screenshot saved")