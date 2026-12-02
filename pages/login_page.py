from selenium.webdriver.common.by import By
from locators.login_locators import LoginLocators
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    def __init__(self, driver):
        self.driver = driver

    def wait_for_element(self,locator):
        wait = WebDriverWait(self.driver, 10)
        element = wait.until(EC.visibility_of_element_located(locator))
        return element

    def enter_username(self, username):
        username_field = self.wait_for_element(LoginLocators.USERNAME)
        username_field.send_keys(username)

        #self.driver.find_element(*LoginLocators.USERNAME).send_keys(username)

    def enter_password(self, password):
        password_field = self.wait_for_element(LoginLocators.PASSWORD)
        password_field.send_keys(password)

        #self.driver.find_element(*LoginLocators.PASSWORD).send_keys(password)
    def wait_for_clickable(self, locators):
        wait = WebDriverWait(self.driver,10)
        element = wait.until(EC.element_to_be_clickable(locators))
        return element

    def click_login(self):
        login_button = self.wait_for_clickable(LoginLocators.LOGIN_BUTTON)
        login_button.click()
        #self.driver.find_element(*LoginLocators.LOGIN_BUTTON).click()


    def get_success_message(self):
        message = self.wait_for_element(LoginLocators.SUCCESS_MESSAGE)
        return message.text


    # #wait method to implement
    # def enter_username(self, username):
    #     wait = WebDriverWait(self.driver,10)
    #     username_field = wait.until(
    #         EC.visibility_of_element_located(LoginLocators.USERNAME)
    #     )
    #     username_field.send_keys(username)
