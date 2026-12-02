from selenium.webdriver.common.by import By

class LoginLocators:
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login")
    SUCCESS_MESSAGE = (By.ID, "flash")

