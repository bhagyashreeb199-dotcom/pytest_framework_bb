from selenium.webdriver.common.by import By
from selenium.webdriver.support.expected_conditions import element_to_be_clickable
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class JsonLoginPage():
    def __init__(self,driver):
        self.driver = driver

    username = (By.ID, "username")
    password = (By.ID, "password")
    login_button = (By.XPATH,"//button[@type = 'submit']")
    success_message = (By.ID, "flash")

    def enter_username(self,username):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.username))
        element.send_keys(username)

    def enter_password(self,password):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.password))
        element.send_keys(password)

    def click_login(self):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.login_button))
        element.click()

    def get_success_message(self):
        element = WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(self.success_message))
        return element.text



