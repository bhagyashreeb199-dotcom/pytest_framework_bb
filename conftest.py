import pytest # give access to pytest functionality and hooks
from selenium import webdriver
from pathlib import Path  #helps to create folders and manage files path

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    try:
        yield driver
    finally:
        driver.quit()

@pytest.fixture   # tell pytest this is the fixture
def open_login_page(browser): # is the fixture name and browser is its dependency. pytest execute the browser fixture first
    browser.get("https://the-internet.herokuapp.com/login") #open the login website
    return browser  # passes the same browser object to the test







#Automatic screenshot on test failure
# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, call):
#
#     outcome = yield
#     report = outcome.get_result()
#
#     if report.when == "call" and report.failed:
#
#         browser = item.funcargs.get("browser")
#
#         if browser:
#             Path("screenshots").mkdir(exist_ok=True)
#
#             screenshot_path = Path("screenshots") / f"{item.name}.png"
#
#             browser.save_screenshot(str(screenshot_path))
#
#             print(f"Screenshot saved: {screenshot_path}")
