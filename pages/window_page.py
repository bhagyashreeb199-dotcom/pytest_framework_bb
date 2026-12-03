from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class WindowPage:
    def __init__(self, driver):
        self.driver = driver

    click_here = By.XPATH, "//a[text() = 'Click Here']"

    def click_here_window(self):
        self.driver.find_element(*self.click_here).click()

    def get_parent_window(self):
        return self.driver.current_window_handle

    def get_all_window(self):
        return self.driver.window_handles

    def switch_to_child_window(self, parent):
        WebDriverWait(self.driver,10).until(EC.number_of_windows_to_be(2))

        for window in self.driver.window_handles:
            if window != parent:
                self.driver.switch_to.window(window)
                break

    def close_current_window(self):
        self.driver.close()

    def switch_to_parent_window(self, parent):
        self.driver.switch_to.window(parent)
