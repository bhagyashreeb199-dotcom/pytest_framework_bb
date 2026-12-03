from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class HoverPage:

    def __init__(self, driver):
        self.driver = driver

    first_user = (By.XPATH, "(//div[@class='figure'])[1]")

    first_user_name = (By.XPATH, "(//div[@class='figure'])[1]//h5")

    def hover_over_first_user(self):

        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.first_user))

        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    def get_hover_text(self):

        element = WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(self.first_user_name))

        return element.text






