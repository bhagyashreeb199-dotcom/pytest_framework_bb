from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class DoubleClickPage():
    def __init__(self,driver):
        self.driver = driver

    copy_text = (By.XPATH,"//button[@ondblclick = 'myFunction1()']")

    def double_click_button(self):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.copy_text))

        actions = ActionChains(self.driver)
        actions.double_click(element).perform()

    def get_copy_button_text(self):

        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.copy_text))
        return element.text