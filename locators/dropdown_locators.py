from selenium.webdriver.common.by import By

class DropdownLocators:
    DROPDOWN = (By.ID, "dropdown")

    CUSTOM_DROPDOWN = (By.ID, "withOptGroup")
    OPTION = (By.XPATH, "//*[normalize-space()='Group 2, option 1']")
