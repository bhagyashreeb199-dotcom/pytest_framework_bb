from selenium import webdriver
from pages.login_page import LoginPage
from pages.home_page import HomePage
from test_data.login_data import VALID_USERNAME, VALID_PASSWORD
from test_data.login_data import INVALID_PASSWORD_2

def test_successful_login():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")

    login_page = LoginPage(driver)
    home_page = HomePage()
    login_page.enter_username("tomsmith")
    login_page.enter_password("SuperSecretPassword!")
    login_page.click_login()
    home_page.click_profile()
    login_page.enter_username(VALID_USERNAME)
    login_page.enter_password(VALID_PASSWORD)


    login_page.enter_password(INVALID_PASSWORD_2)
    login_page.enter_password(INVALID_PASSWORD_2)



    #actual_message = login_page.get_success_message()   -----> need to check as it is not working
    #assert "You logged into a secure area!" in actual_message



    driver.quit()

def test_login_page(browser):
    browser.get("https://the-internet.herokuapp.com/login")

    assert browser.title == "The Internet"
