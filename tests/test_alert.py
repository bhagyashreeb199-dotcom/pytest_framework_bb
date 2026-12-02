from pages.alert_page import AlertPage
from selenium.webdriver.common.by import By

def test_js_alert(browser):
    browser.get("https://the-internet.herokuapp.com/javascript_alerts")
    alert_page = AlertPage(browser)
    # for accept alert (ok button) ------
    # alert_page.click_js_alert()
    # alert_text = alert_page.get_alert_text()
    # assert alert_text == "I am a JS Alert"
    # alert_page.accept_alert()

    # for cancel button (Dismiss button) -------
    alert_page.click_js_confirm()
    alert_page.dismiss_js_alert()
    result = browser.find_element(By.ID, "result").text

    assert result == "You clicked: Cancel"



