from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class RightClickPage():
    def __init__(self,driver):
        self.driver = driver

    right_click = (By.XPATH,"//*[@id='alertBtn']")

    def right_click_button(self):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.right_click))

        actions = ActionChains(self.driver)
        actions.context_click(element).perform()

    def get_the_simple_alert_text(self):

        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.right_click))
        return element.text


