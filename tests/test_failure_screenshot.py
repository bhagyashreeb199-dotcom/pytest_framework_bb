from selenium.webdriver.common.by import By


def test_failure_screenshot(browser):
    browser.get("https://the-internet.herokuapp.com/")

    element = browser.find_element(By.ID, "wrong_id")

    assert element is not None