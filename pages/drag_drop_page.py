from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

class DragDropPage():
    def __init__(self,driver):
        self.driver = driver

        source_element = (By.XPATH, "//div[@id='draggable']")
        target_element = (By.XPATH, "//div[@id='droppable']")




