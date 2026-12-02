from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

class AlertPage:
    def __init__(self, driver):
        self.driver = driver

    # OK button alert code
    # js_alert_button = (By.XPATH, "//button[text()='Click for JS Alert']")
    #
    # def click_js_alert(self):
    #     self.driver.find_element(*self.js_alert_button).click()
    #
    # def get_alert_text(self):
    #     alert = WebDriverWait(self.driver,10).until(EC.alert_is_present())
    #     return alert.text
    #
    # def accept_alert(self):
    #     alert = self.driver.switch_to.alert
    #     alert.accept()

    # CANCEL button alert code
    js_confirm_button = By.XPATH,"//button[text()='Click for JS Confirm']"


    def click_js_confirm(self):
        self.driver.find_element(*self.js_confirm_button).click()

    def dismiss_js_alert(self):
        alert = WebDriverWait(self.driver,10).until(EC.alert_is_present())
        alert.dismiss()



